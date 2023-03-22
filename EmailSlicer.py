# Collect email from user 
# split the email using the @ 
# set the front part as username, later part as domain 




def main():
    print(" Welcome Anon, This is a email slicer")
    print("")
    email_input = input(" Anon what's your email address? :  ")

    (username, domain) = email_input.split("@")
    (domain, extension) = domain.split(".")

    print("Username: ", username)
    print("Domain: ", domain)
    print("Extension: " , extension)
    print("\n")

while True:

    main() 