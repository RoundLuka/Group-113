items = ["Mug", "Plate", "Fork"]
# index:   0        1        2

# რომ მივწდე სიაში კონკრეტულ ერთ ელემენტს ამისათვის:
# ვწერ სიის სახელს, რომელსაც მოსევს [] - კვადრატული ბრჩხილი
# და ამ ბრჩხილებში იწერება გამოსტანი [ელემენტის ინდექსი] ანუ პოზიცია

# print(items[0])
# print(items[1])
# print(items[2])

# for object in items:
#     if object == "Spoon":
#         print('Already added')
#     else:
#         items.append(object)

langauges = ["Python", "HTML", "CSS", "Javascript", "Lua", "SQL", "Typescript", "React", "Next.js", "Node.js"]
#               0         1      2        3


print(langauges[::-1])

# slice - ჩამოჭრა
# slicing - ჩამოჭრა ნიშნავს ქვესიის ქვესმირვალის გამოტანას, რომელიც ხდება 
# ინდექსების საშვლებით ამ დროს საჭიროა სამი პარამეტრი: start, stop, step
# თითოეული მათგანი გამოიყოფა ორწერტილი :

# start - inclusive = ითვლება
# stop - exclusive = არ ითვლება
# სიის_სახელი[დასწყისი:დასარული:ნაბიჯი]



# მონცამეთა სტქურუტები:
# სია - ცვლადებადი
# string - უცვლელი

# mutable - შეცვლადი
# immutable - შეუცვლელი

# sequence
full_name = "Gabriel Bakurdaze"

print(full_name[::-1])