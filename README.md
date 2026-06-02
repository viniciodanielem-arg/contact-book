Title: Contact Book CLI

Description: A command-line contact management application built with Python.

Features:
- Add contacts
- Remove contacts
- Search contacts
- Persistent JSON storage
- Input validation

Built using:
- OOP
- File I/O
- JSON
- Exception handling
- Modular Python architecture

## Setup

Clone the repository:

```bash
git clone <repo-url>
cd contact-book
```

Create virtual environment:

```bash
python -m venv venv
```

Activate virtual environment:

Mac/Linux:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

## Example Usage

```text
Main Menu:
1. add a contact
2. remove a contact
3. search for a contact
4. list contacts
5. quit

Enter your choice: 1

Enter contact's name: Alice
Enter contact's phone number: 07700900123
Enter contact's email: alice@example.com

Main Menu:
1. add a contact
2. remove a contact
3. search for a contact
4. list contacts
5. quit

Enter your choice: 4

1: Alice | 07700900123 | alice@example.com
```