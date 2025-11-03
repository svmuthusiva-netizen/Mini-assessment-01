def outer(name):
   def inner():
        print("Hello,",name)
   return inner
greet=outer("Muthu")
greet()
def outer_add(a,b):
   def inner_square(x):
      return x*x
   sum_val=a+b
   return inner_square(sum_val)
result=outer_add(5,15)
print("Results:" ,result)