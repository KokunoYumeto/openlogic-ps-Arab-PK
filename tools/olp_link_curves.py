#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import math, sys
from fractions import Fraction as F
import olp_link_pdf as base
quad = sys.modules[__name__]
fill = sys.modules[__name__]

def unpoint(value):
    return tuple(F(*x) for x in value)


def segments(outline):
    """Expand the recorded quadratic calls into their exact Bezier segments."""
    result = []
    current = start = None
    for command_index, (command, arguments) in enumerate(outline['exact_outline_commands']):
        assert all(x is not None for x in arguments), 'Unenumerated all-off-curve contour.'
        points = [unpoint(x) for x in arguments]
        if command == 'moveTo':
            assert len(points) == 1 and current is None
            current = start = points[0]
        elif command == 'lineTo':
            assert current is not None
            for subindex, endpoint in enumerate(points):
                result.append((command_index, subindex, (current, endpoint)))
                current = endpoint
        elif command == 'qCurveTo':
            assert current is not None and len(points) >= 2
            controls, endpoint = points[:-1], points[-1]
            for subindex, control in enumerate(controls):
                end = endpoint if subindex == len(controls)-1 else tuple((a+b)/2 for a,b in zip(control, controls[subindex+1]))
                result.append((command_index, subindex, (current, control, end)))
                current = end
        elif command == 'closePath':
            assert current is not None and start is not None and not points
            result.append((command_index, 0, (current, start)))
            current = start = None
        elif command == 'endPath':
            assert current is not None and not points
            current = start = None
        else:
            raise AssertionError(('Non-quadratic command requires its separate exact relation.', command))
    assert current is None
    return result


def evaluate(points, t):
    work = list(points)
    while len(work) > 1:
        work = [tuple((1-t)*a+t*b for a,b in zip(p,q)) for p,q in zip(work,work[1:])]
    return work[0]


def parameters(points):
    result = {F(0), F(1)}
    assert len(points) in [2, 3]
    if len(points) == 3:
        for axis in [0, 1]:
            a,b,c = [p[axis] for p in points]
            denominator = a-2*b+c
            if denominator:
                t = (a-b)/denominator
                if 0 < t < 1:
                    result.add(t)
                    assert 2*((1-t)*(b-a)+t*(c-b)) == 0
    return sorted(result)

def split_interval(points, a, b):
    start, end = quad.evaluate(points,a), quad.evaluate(points,b)
    if len(points) == 2: return (start,end)
    assert len(points) == 3
    derivative_half = tuple((1-a)*(q-p)+a*(r-q) for p,q,r in zip(*points))
    control = tuple(p+(b-a)*d for p,d in zip(start,derivative_half))
    result = (start,control,end)
    for t in [F(0),F(1,2),F(1)]:
        assert quad.evaluate(result,t) == quad.evaluate(points,a+(b-a)*t)
    return result


def monotone_parts(points):
    cuts = [F(0),F(1)]
    if len(points) == 3:
        a,b,c = [p[1] for p in points]
        denominator = a-2*b+c
        if denominator:
            t = (a-b)/denominator
            if 0 < t < 1: cuts.insert(1,t)
    return list(zip(cuts,cuts[1:]))


def winding(point, curves):
    """Count exact signed horizontal-ray intersections of monotone arcs."""
    count = 0; crossings = []
    x,y = point
    for command,subindex,points in curves:
        for start,end in monotone_parts(points):
            p,q = quad.evaluate(points,start),quad.evaluate(points,end)
            if y in [p[1],q[1]]: return None
            if not min(p[1],q[1]) < y < max(p[1],q[1]): continue
            sign = 1 if q[1] > p[1] else -1
            lo,hi = start,end
            for depth in range(96):
                segment = split_interval(points,lo,hi)
                xmin,xmax = min(p[0] for p in segment),max(p[0] for p in segment)
                if xmin > x or xmax < x:
                    right = xmin > x
                    if right: count += sign
                    crossings.append({'command_index':command,'subsegment':subindex,
                        'parameter_interval':[base.rational(lo),base.rational(hi)],
                        'intersection_x_enclosure':[base.rational(xmin),base.rational(xmax)],
                        'strictly_right_of_point':right,'signed_count':sign if right else 0})
                    break
                mid = (lo+hi)/2; at = quad.evaluate(points,mid)
                if at == point: return None
                if at[1] == y:
                    right = at[0] > x
                    if right: count += sign
                    crossings.append({'command_index':command,'subsegment':subindex,
                        'exact_parameter':base.rational(mid),'exact_intersection':base.matrix(at),
                        'strictly_right_of_point':right,'signed_count':sign if right else 0})
                    break
                if (at[1] < y) == (sign > 0): lo = mid
                else: hi = mid
            else:
                return None
    assert count == sum(x['signed_count'] for x in crossings)
    return {'point':base.matrix(point),'nonzero_winding_number':count,'all_ray_crossings':crossings}

def sqrt_interval(value, scale=10**12):
    assert value >= 0
    integer = math.isqrt((value.numerator * scale * scale) // value.denominator)
    low = F(integer, scale)
    high = low if low * low == value else F(integer + 1, scale)
    assert low * low <= value <= high * high
    return low, high


def tangent(points, side):
    pairs = [(p, points[0]) for p in points[1:]] if side == 'start' else [(points[-1], p) for p in reversed(points[:-1])]
    for a, b in pairs:
        value = tuple(x-y for x, y in zip(a, b))
        if any(value): return value
    return None


def stationary(points):
    if len(points) != 3: return None
    a = tuple(y-x for x, y in zip(points[0], points[1]))
    b = tuple(y-x for x, y in zip(points[1], points[2]))
    for t in [x/(x-y) for x, y in zip(a, b) if x != y]:
        if 0 < t < 1 and all((1-t)*x+t*y == 0 for x, y in zip(a, b)): return t
    return None


def join_domain(outline, matrix, width):
    contours = []; contour = []; closures = []; unhandled = []
    for command, subsegment, points in quad.segments(outline):
        transformed = tuple(base.point(point, matrix) for point in points)
        operation = outline['exact_outline_commands'][command][0]
        empty = all(point == transformed[0] for point in transformed)
        if empty and operation == 'closePath':
            closures.append({'command': command, 'point': base.matrix(transformed[0]), 'closed_endpoint_identity': True})
        elif empty:
            unhandled.append({'command': command, 'subsegment': subsegment, 'reason': 'NON_CLOSING_ZERO_LENGTH_SEGMENT'})
        else:
            root = stationary(transformed)
            if root is not None: unhandled.append({'command': command, 'subsegment': subsegment, 'reason': 'INTERIOR_STATIONARY_TANGENT', 'parameter': base.rational(root)})
            contour.append((command, subsegment, transformed))
        if operation == 'closePath':
            assert contour and contour[-1][2][-1] == contour[0][2][0]
            contours.append(contour); contour = []
    assert not contour
    joins = []
    if not unhandled:
        for contour_index, contour in enumerate(contours):
            for index, outgoing in enumerate(contour):
                incoming = contour[index-1]
                vertex = incoming[2][-1]; assert vertex == outgoing[2][0]
                a, b = tangent(incoming[2], 'end'), tangent(outgoing[2], 'start')
                assert a is not None and b is not None
                dot = sum(x*y for x, y in zip(a, b))
                norm_square = sum(x*x for x in a) * sum(x*x for x in b)
                low, high = sqrt_interval(norm_square); assert low > 0
                cos_low, cos_high = (dot/high, dot/low) if dot >= 0 else (dot/low, dot/high)
                cos_low, cos_high = max(F(-1), cos_low), min(F(1), cos_high)
                assert -1 <= cos_low <= cos_high <= 1
                radical = None
                if cos_high < F(-49, 50):
                    radius = width/2; status = 'MITER_LIMIT_EXCEEDED_BEVEL_HALF_WIDTH_RADIUS'
                elif cos_low > -1:
                    square = width*width/(2*(1+cos_low)); rlow, rhigh = sqrt_interval(square)
                    radius = min(5*width, rhigh); status = 'RATIONAL_UPPER_BOUND_FOR_ACTUAL_JOIN_RADIUS'
                    radical = {'squared_upper_radius': base.rational(square), 'sqrt_interval': base.matrix((rlow, rhigh))}
                else:
                    radius = 5*width; status = 'FINITE_LIMIT_RADIUS_RETAINED_FOR_BOUNDARY_INTERVAL'
                assert width/2 <= radius <= 5*width
                joins.append({'contour': contour_index, 'incoming': list(incoming[:2]), 'outgoing': list(outgoing[:2]),
                    'user_vertex': base.matrix(vertex), 'incoming_tangent': base.matrix(a), 'outgoing_tangent': base.matrix(b),
                    'dot': base.rational(dot), 'squared_norm_product': base.rational(norm_square),
                    'norm_product_sqrt_interval': base.matrix((low, high)), 'turn_cosine_interval': base.matrix((cos_low, cos_high)),
                    'bevel_cosine_threshold': [-49, 50], 'radius_derivation': radical,
                    'user_radius_upper': base.rational(radius), 'status': status})
    return {'contours': len(contours), 'exact_nonzero_segment_count': sum(len(x) for x in contours),
        'zero_length_closePath_endpoint_identities': closures, 'unhandled_exact_cases': unhandled, 'joins': joins}

def strictly_inside(point, rect):
    return rect[0] < point[0] < rect[2] and rect[1] < point[1] < rect[3]


def strict_curve_separation(curves, rectangle):
    partitions = []
    for command, sub, points in curves:
        queue = [(F(0), F(1), 0)]
        while queue:
            a, b, depth = queue.pop()
            segment = fill.split_interval(points, a, b)
            box = [min(p[0] for p in segment), min(p[1] for p in segment),
                max(p[0] for p in segment), max(p[1] for p in segment)]
            side = ('left' if box[2] < rectangle[0] else 'right' if box[0] > rectangle[2]
                else 'below' if box[3] < rectangle[1] else 'above' if box[1] > rectangle[3] else None)
            if side:
                partitions.append({'command': command, 'subsegment': sub,
                    'parameter_interval': base.matrix((a, b)), 'exact_control_hull': base.matrix(box),
                    'strict_separating_side': side})
                continue
            middle = (a + b) / 2; point = quad.evaluate(points, middle)
            if strictly_inside(point, rectangle):
                return {'status': 'EXACT_BOUNDARY_POINT_INSIDE_NEW_STRIP', 'command': command,
                    'subsegment': sub, 'parameter': base.rational(middle), 'point': base.matrix(point),
                    'preceding_separated_partitions': partitions}
            if depth >= 32:
                return {'status': 'EXACT_STRICT_SEPARATION_DEPTH_PENDING',
                    'command': command, 'subsegment': sub, 'parameter_interval': base.matrix((a, b)),
                    'exact_control_hull': base.matrix(box), 'preceding_separated_partitions': partitions}
            queue.extend([(middle, b, depth + 1), (a, middle, depth + 1)])
    center = ((rectangle[0] + rectangle[2]) / 2, (rectangle[1] + rectangle[3]) / 2)
    winding = fill.winding(center, curves)
    if winding is not None:
        return {'status': 'ALL_CURVES_STRICTLY_SEPARATED_FROM_CLOSED_STRIP',
            'all_partitions': partitions, 'exact_center_winding': winding}
    return {'status': 'CENTER_WINDING_EXCEPTION_PENDING', 'all_partitions': partitions}

