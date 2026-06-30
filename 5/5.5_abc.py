role = str(input())

match role:
    case "admin":
        print("allowed") 
    case "user":  
        print("allowed with restrictions")
    case _:
        print("not allowed")
