n=int(input("Enter the number of element in List A:"))
A=[]
for i in range(n):
    value=int(input(f"Enter element{i+1}:"))
    A.append(value)
    print("\n List A:",A)
    m=int(input("\n Enter the number of elements in List B:"))
    B=[]
    for i in range(m):
        value=int(input("\n Enter element{i+1}:"))
        B.append(value)
        print("List B:",B)
        print("\n---LIST OPERATIONAS---")
        print("concatenation(A+2):",A+B)
        print("Repetition(A*2):",A*2)
        search_value=int(input("Enter a value to search in List A:"))
        print("|s",search_value,"Present in A?",search_value in A)
        print("|s",search_value,"absent from A?",search_value not in A)
        if len(A)>0:
            index=int(input("Enter index to update in List A:"))
            if_len(A)<=index<len(A):
                new_value=int(input("Enter the new value:"))
                A[index]=new_value
                print("List A after updating:",A)
                else:
                    print("Invalid index.List A is unchanged")
                    delete_index=int(input("Enter index to delete from List A:"))
                    if_len(A)<=delete_index<len(A):
                        del A[delete_index]
                        print("List A after deletion:",A)
                        else:
                            print("Invalid index.List A is unchanged")
                            else:
                                print("List A is empty;update and deletion are skipped")
                                print("\n---BUILT-IN FUNCTIONS---")
                                if len(A)>0:
                                    print("Length:",len(A))
                                    print("Minimum:",min(A))
                                    print("Maximum:",max(A))
                                    print("sum:",sum(A))
                                    print("sorted list:",sorted(A))
                                    else:
                                        print("List A is empty;numeric functions are skipped")
                                        print("\n---LIST METHODS---")
                                        value=int(input("Enter a value to append:"))
                                        A.append(value)
                                        print("After append():",A)
                                        extra=input("Enter additional integers seperated by spaces(or press Enter):").strip()
                                        if extra:
                                            extra_values=list(map(int,extra.split()))
                                            A.extend(extra_values)
                                            print("After extend():",A)
                                            insert_index=int(input("Enter index for insertion:"))
                                            insert_value=int(input("Enter value to insert:"))
                                            if_len(A)<=insert_index<=len(A):
                                                A.insert(insert_index,insert_value)
                                                print("After insert():",A)
                                                else:
                                                    print("Invalid insertion index.List A is unchanged")
                                                    remove_value=int(input("Enter a value to remove:"))
                                                    if remove_value in A:
                                                        A.remove(remove_value)
                                                        print("After remove():",A)
                                                        else:
                                                            print("value not found.List A is unchanged.")
                                                            if len(A)>0:
                                                                removed=A.pop()
                                                                print("Element removed by pop():",removed)
                                                                print("After pop():",A)
                                                                else:
                                                                    print("List is empty;pop()is skipped")
                                                                    A.sort()
                                                                    print("After sort():",A)
                                                                    A.reverse()
                                                                    print("After reverse():",A)
                                                                    count_value=int(input("Enter a value to count:"))
                                                                    print("\n Final list A:",A)
                                                                    print("program completed successfully")
                                            
                                
                    
