# Write your CUSTOM search algorithm (a function) and an sorting algorithm (a function) AS DESCRIBED IN THE ASSIGNMENT INSTRUCTIONS here
# You MAY NOT USE any pre-built python functions
def partition(contacts, low, high):
    mid = (low + high) // 2
    pivot = contacts[mid]
    contacts[mid], contacts[high] = contacts[high], contacts[mid]
    boundary = low
    for i in range(low, high):
        if contacts[i] < pivot:
            contacts[i], contacts[boundary] = contacts[boundary], contacts[i]
            boundary += 1
    contacts[high], contacts[boundary] = contacts[boundary], contacts[high]
    return boundary
def quick_recurse(contacts, low, high):
    if low >= high:
        return

    pivot_position = partition(contacts, low , high)

    quick_recurse(contacts , low, pivot_position -1)
    quick_recurse(contacts, pivot_position + 1, high)

def quick_sort(contacts):
    quick_recurse(contacts, 0, len(contacts) -1)

def binary_search(contact_list, lower_inex, upper_index, target_contact):
    if lower_inex <= upper_index:
        mid_index = (lower_inex + upper_index) // 2

        if contact_list[mid_index] == target_contact:
            return mid_index
        elif (contact_list[mid_index] > target_contact):
            return binary_search(contact_list, lower_inex, mid_index - 1, target_contact)
        else:
            return binary_search(contact_list, mid_index + 1, upper_index, target_contact)
    
    return -1  



    