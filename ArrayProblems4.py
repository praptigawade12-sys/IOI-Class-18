print("PART 1 - SLICES AND THIER SUM")
a = [-4,6,2,0,0,1,1]
print("Full array :",a)
print("[:2] :",a[:2])
print("[3:] :",a[3:])
print("Left side sum :",sum(a[:2]))
print("Right side sum :",sum(a[3:]))

print("\n\nPART 2 - BALANCE AT EVERY INDEX")
for i in range(len(a)):
    l = sum(a[:i])
    r = sum(a[i+1:])
    print("Index :",i,"-> Left :",l,"Right :",r)

print("\n\nPART 3 - Equilibrilum Point")
for i in range(len(a)):
    if sum(a[:i]) == sum(a[i+1:]):
        print("Equilibrium Point : Index -",i,", Element -",a[i])

print("PART 4 - GROWING SUBARRAY WINDOW")
a = [3,6,2,2,56,1,0,9]
target = 10
print("Full array -",a,", Target -",target)
curr = 0
for i in range(1,len(a)):
    curr += a[i]
    print("[ 1 to",i,"] - ",a[1:i+1]," -> Sum :",curr)
    if curr >= target:
        break

print("\n\nPART 5 - Find Subarray with Target sum")
a = [7,2,9,3,8,0,3,8]
target = 20
found = False
for i in range(len(a)):
    if found:
        break
    curr = 0
    for j in range(i,len(a)):
        curr += a[j]
        if curr == target:
            print("Target Found - From Indexes",i,"to",j," - ",a[i:j+1])
            found = True
            break
        if target < curr:
            break
if not found:
    print("Target not found")