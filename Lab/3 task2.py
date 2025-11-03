

child1 = "Ali "
child2 = "Hassan"
print("Enter the Height of %s in feet ==> " % child1)
height1 = int(input())

print("Enter the Height of %s in feet ==> " % child2)
height2 = int(input())

if height1 < height2:
    print ("%s is shorter than %s" % (child1 , child2))
    max_height = height2
if height1 >= height2:
    print ("%s is taller" %child1)
    max_height = height1
print ("The tallest height is %d feet" % max_height)

if height1 == height2:
    print ("%s and %s are of equal height" % (child1 , child2))