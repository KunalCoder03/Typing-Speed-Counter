import time

print ("=" * 50)
print ("Python Typing Speed Counter")
print ("=" * 50)

sentence = "the quick brown fox jumps over the lazy dog"

print ("\nType the following sentence as fast as you can:\n")
print (sentence)

input("\nPress enter when you are ready: ")

start = time.time ()

typed = input("\nStart Typing:\n")

end = time.time ()

time_taken = end - start

words = len (typed.split())

wpn = (words/time_taken) * 60

print ("\n==========Result==========")
print (f"Time taken: {time_taken:.2f} seconds")
print (f"Words typed: {words}")
print (f"Words per minute: {wpn:.2f}wpn")

if typed == sentence:
    print ("✅ Perfect! No Mistakes")
else:
    print ("❌ There were some mistakes in your typing.")