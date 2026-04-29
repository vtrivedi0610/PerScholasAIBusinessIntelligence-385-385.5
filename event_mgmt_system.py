
from datetime import datetime, date

events = {}

def add_event():
    event_name = input('Enter the Event name: ')
    date_input = input('Enter the event date (YYYY-MM-DD): ')

    try:
        # Convert string into a datetime object with '.strptime()'
        # used .date() to remove the timestamp but keep the date
        event_date = datetime.strptime(date_input, '%Y-%m-%d').date()
        print(event_date)
    except ValueError:
        print('Invalid date formate, Please use YYYY-MM-DD.')
        return # this return will exit the function
    
    # Save the event in the dictionary
    events[event_name] = event_date

    # Confirmation message
    print(f' Success. Added {event_name} to events!')


# Helper Function used to help sort events by date
def get_event_date(item):
    # item looks like: ("Event Name", event_date)
    return item[1]  # Return only the date for sorting

def list_events():
    if len(events) == 0:
        print('No upcoming events')
        return # return will exit this function
    
    print('\n Upcoming Events! 🎉')

    # sort events by date
    # items() method makes a dictionary into a list of item
    sorted_events = sorted(events.items(), key=get_event_date)

    # Go through each event in the sorted list
    for event_name, event_date in sorted_events:

        # Calculate the number of days until the event
        today = date.today()
        days_remaining = (event_date - today).days

        # Display the event information
        print(event_name, "-", event_date, "-", days_remaining, "days remaining")

# Create a delete function
    # check if event exists in dictionary
    # if exists del
    # let user know it has been deleted

def delete_event():
    current_event = input("Enter event to delete: ")

    if current_event in events:
        del events[current_event]
        print(f'right {current_event} has been deleted!')
    else:
        print(f'{current_event} is not in database. Try again')



def main():
    while True:
        print('\n Event Management System')
        print('1. Add Event')
        print('2. List Events')
        print('3. Delete Event')
        print('4. Quit')

        choice = input('Enter your choice: ')

        if choice == "1":
            add_event()
        elif choice == '2':
            list_events()
        elif choice == '3':
            delete_event()
        elif choice == '4':
            print('Program has been closed, Goodbye')
            break
        else:
            #
            print('Invalid Option. Try again.')
            ''


if __name__ == '__main__':
    main()