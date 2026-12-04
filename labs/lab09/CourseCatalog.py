from CourseCatalogNode import CourseCatalogNode


class CourseCatalog:
    def __init__(self):
        self.root = None

    def _find(self, department, courseId):
        key = (department.upper(), courseId)
        cur = self.root
        while cur is not None:
            curKey = (cur.department, cur.courseId)
            if key == curKey:
                return cur
            elif key < curKey:
                cur = cur.left
            else:
                cur = cur.right
        return None

    def _inOrder(self, node):
        if node is None:
            return ""
        return self._inOrder(node.left) + str(node) + self._inOrder(node.right)

    def _preOrder(self, node):
        if node is None:
            return ""
        return str(node) + self._preOrder(node.left) + self._preOrder(node.right)

    def _postOrder(self, node):
        if node is None:
            return ""
        return self._postOrder(node.left) + self._postOrder(node.right) + str(node)

    def _count(self, node, counts):
        if node is None:
            return
        self._count(node.left, counts)
        counts[node.department] = counts.get(node.department, 0) + 1
        self._count(node.right, counts)

    def addCourse(self, department, courseId, courseName, lecture, sections):
        newNode = CourseCatalogNode(department, courseId, courseName, lecture, sections)
        if self.root is None:
            self.root = newNode
            return True

        key = (newNode.department, newNode.courseId)
        cur = self.root
        while True:
            curKey = (cur.department, cur.courseId)
            if key == curKey:
                return False
            elif key < curKey:
                if cur.left is None:
                    cur.left = newNode
                    newNode.parent = cur
                    return True
                cur = cur.left
            else:
                if cur.right is None:
                    cur.right = newNode
                    newNode.parent = cur
                    return True
                cur = cur.right

    def addSection(self, department, courseId, section):
        node = self._find(department, courseId)
        if node is None:
            return False
        node.sections.append(section)
        return True

    def inOrder(self):
        return self._inOrder(self.root)

    def preOrder(self):
        return self._preOrder(self.root)

    def postOrder(self):
        return self._postOrder(self.root)

    def getAttendableSections(self, department, courseId, availableDay, availableTime):
        node = self._find(department, courseId)
        if node is None:
            return ""
        result = ""
        for section in node.sections:
            if (section.day == availableDay
                    and section.time[0] >= availableTime[0]
                    and section.time[1] <= availableTime[1]):
                result += str(section) + "\n"
        return result

    def countCoursesByDepartment(self):
        counts = {}
        self._count(self.root, counts)
        return counts

    # ---------- lab09: removal ----------
    def _getSuccessor(self, node):
        # successor of a node with two children: leftmost node of its right subtree
        cur = node.right
        while cur.left is not None:
            cur = cur.left
        return cur

    def _replaceInParent(self, node, newChild):
        # point node's parent (or root) at newChild instead of node
        if node.parent is None:
            self.root = newChild
        elif node is node.parent.left:
            node.parent.left = newChild
        else:
            node.parent.right = newChild
        if newChild is not None:
            newChild.parent = node.parent

    def removeSection(self, department, courseId, section):
        node = self._find(department, courseId)
        if node is None or section not in node.sections:
            return False
        node.sections.remove(section)
        return True

    def removeCourse(self, department, courseId):
        node = self._find(department, courseId)
        if node is None:
            return False

        if node.left is not None and node.right is not None:
            succ = self._getSuccessor(node)
            node.department = succ.department
            node.courseId = succ.courseId
            node.courseName = succ.courseName
            node.lecture = succ.lecture
            node.sections = succ.sections
            node = succ  

        child = node.left if node.left is not None else node.right
        self._replaceInParent(node, child)
        return True