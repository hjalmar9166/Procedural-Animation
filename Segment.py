import math
import vector

class Segment:
    parent = None
    child = None

    def __init__(self, x, y, r, angle_con_l, angle_con_r):
        self.position = (x, y)
        self.r = r
        self.angle_constraint = (angle_con_l, angle_con_r)

    def get_direction(self):
        """
        Get the direction in which the segment is turned.
        :return tupel: Normalised 2D tuple vector pointing toward the segment's target.
        If the segment does not have a parent: return None.
        """
        if self.parent == None:
            if self.child != None:
                return self.child.get_direction()
            return None

        # Get distance vector from this segment to its parent.
        dir_vec = vector.sub(self.parent.position, self.position)
        return vector.normalise(dir_vec)

    def get_left(self):
        """
        Get the coördiante of the left "side" of the segment; the
        point one radius from the centre perpendicular to the directon
        of the segment on the left side.
        :return tuple: 2D tuple vector of the left side.
        """
        left_vec = vector.mul(self.r, vector.rotate(math.pi/2, self.get_direction()))
        return vector.add(self.position, left_vec)
    
    def get_right(self):
        """
        Get the coördiante of the right "side" of the segment; the
        point one radius from the centre perpendicular to the directon
        of the segment on the right side.
        :return tuple: 2D tuple vector of the right side.
        """
        left_vec = vector.mul(self.r, vector.rotate(-math.pi/2, self.get_direction()))
        return vector.add(self.position, left_vec)

    def create_child(self, direction, r, angle_con_l, angle_con_r):
        """
        Creates and links a new segment as a child to the segment in question.
        :direction tuple: 2D tuple vector of the decired direction in which the child
        should be placed in comparision the the parent.
        :r float: Radius of the child segment.
        :angle_con_l float: Angle constraint for left angle.
        :angle_con_r float: Angle constraint for right angle.
        :return Segment: Returns the child segment if created, otherwise None.
        """
        # If this segment already has a child,
        # a new one cannot be created.
        if not (self.child == None):
            return None

        # Make sure direction is normalised.
        direction = vector.normalise(direction)
        # Child's position is one of its radii from the parent in the decired direction.
        child_pos = vector.add(self.position, vector.mul(r, direction))
        # Create the child segment.
        self.child = Segment(child_pos[0], child_pos[1], r, angle_con_l, angle_con_r)
        self.child.parent = self
        return self.child

    def move_to_point(self, point):
        """
        Move segment to decired point. If the segment has a
        parent, it cannot be moved on its own.
        :point tuple: 2D tuple vector of point to move segment to.
        :return bool: True if segment is allowed to be moved;
        false otherwise.
        """
        # If the segment has a parent, it can't
        # be moved to an abitrarypoint.
        if not (self.parent == None):
            return False

        self.position = point
        return True

    def move_to_parent(self):
        """
        Moves the segment in the direction of its parent's position so that the
        parent is one radius away. If the segment does not have a parent, it
        cannot be moved this way.
        :return bool: True if segment can be moved to a parent; false otherwise.
        """
        # If the segment has no parent, it can't
        # be moved to one.
        if self.parent == None:
            return False

        dir_to_target = vector.normalise(vector.sub(self.parent.position, self.position))
        self.position = vector.sub(self.parent.position, vector.mul(self.r, dir_to_target))
        self.position = self.constrain_angle()
        return True

    def constrain_angle(self):
        """
        Re-angle the segment so that it does not violate its angle constraints.
        :return tuple: Re-angled position of the segment.
        """
        # If there are not two segments in front, there
        # is no angle to constrain.
        if self.parent.parent == None:
            return self.position

        parent_direction = self.parent.get_direction()
        con_ind = 0
        if vector.dot(parent_direction, self.get_left()) < 0:
            con_ind = 1

        con_angle = self.angle_constraint[con_ind]
        if math.pi - vector.angle(parent_direction, self.get_direction()) < con_angle:
            if con_ind == 1:
                con_angle = -con_angle

            return vector.add(self.parent.position, vector.mul(self.r, vector.rotate(con_angle, parent_direction)))

        return self.position
