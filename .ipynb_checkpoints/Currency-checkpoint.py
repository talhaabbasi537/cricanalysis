{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 4,
   "id": "d0bda6bd-0cda-4f78-9b0c-062fedbe5881",
   "metadata": {},
   "outputs": [],
   "source": [
    "# loops in python\n",
    "\n",
    "# - 2 types of loops in python!\n",
    "# while = work until condition comes to false! / (work till condition is true}\n",
    "# For = its a type of sequential loop\n",
    "\n",
    "#print a table\n",
    "#num=int(input(\"Enter a num of table:\"))\n",
    "\n",
    "#num=10\n",
    "\n",
    "#while num>=0:\n",
    "#    print(f\"I am under the loop!{num}\")\n",
    " #   num=num-1\n",
    "#else:\n",
    "   # print(\"I am now outside the loop\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 8,
   "id": "0ea8f8c9-bd07-4702-9a40-522c83a99cba",
   "metadata": {},
   "outputs": [
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Enter a number of Table you want to print: 2\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "2 x 1 = 2\n",
      "2 x 2 = 4\n",
      "2 x 3 = 6\n",
      "2 x 4 = 8\n",
      "2 x 5 = 10\n",
      "2 x 6 = 12\n",
      "2 x 7 = 14\n",
      "2 x 8 = 16\n",
      "2 x 9 = 18\n",
      "2 x 10 = 20\n"
     ]
    },
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Do you want to continue?: Press any from below: 1 : No, 2 : Yes 3\n",
      "Enter a number of Table you want to print: 4\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "4 x 1 = 4\n",
      "4 x 2 = 8\n",
      "4 x 3 = 12\n",
      "4 x 4 = 16\n",
      "4 x 5 = 20\n",
      "4 x 6 = 24\n",
      "4 x 7 = 28\n",
      "4 x 8 = 32\n",
      "4 x 9 = 36\n",
      "4 x 10 = 40\n"
     ]
    },
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Do you want to continue?: Press any from below: 1 : No, 2 : Yes 1\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Ok thank you\n"
     ]
    }
   ],
   "source": [
    "#printing table\n",
    "\n",
    "while True:\n",
    "    num=int(input(\"Enter a number of Table you want to print:\"))\n",
    "    start=1\n",
    "    while start<=10:\n",
    "        print(f\"{num} x {start} = {num*start}\")\n",
    "        start=start+1\n",
    "    rerun=int(input(\"Do you want to continue?: Press any from below: 1 : No, 2 : Yes\"))\n",
    "    if rerun == 1:\n",
    "        print(\"Ok thank you\")\n",
    "        break\n",
    "    elif rerun == 2:\n",
    "        print(\"Ok, Continuing...\")\n",
    "        continue\n",
    "    "
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 27,
   "id": "75d4b97e-331a-48a9-adfa-cf337520bf1a",
   "metadata": {},
   "outputs": [
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Enter your User name: rafay\n",
      "Enter your Password: raf12\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "incorrect credentials\n"
     ]
    },
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Do you want to another tray?(yes or no): yes\n",
      "Enter your User name: rafay\n",
      "Enter your Password: rafay123\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Dear rafay, Your Password is correct!\n"
     ]
    }
   ],
   "source": [
    "while True:\n",
    "    name=input(\"Enter your User name:\").lower()\n",
    "    password=input(\"Enter your Password:\")\n",
    "    \n",
    "    if (password==\"Hellow123@\" or password==\"rafay123\") and username==\"rafay\":\n",
    "        print(f\"Dear {name}, Your Password is correct!\")\n",
    "        break\n",
    "    elif (password==\"abc123\") and username==\"umer\":\n",
    "        print(f\"Dear {username}, Your Password is correct!\")\n",
    "        break\n",
    "    else:\n",
    "        print(\"incorrect credentials\")\n",
    "    rerun=input(\"Do you want to another tray?(yes or no):\").lower()\n",
    "    if rerun==\"yes\":\n",
    "       continue\n",
    "    elif rerun==\"no\":\n",
    "        break\n",
    "    else:\n",
    "        break"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 37,
   "id": "e700e04e-2883-4885-b4b5-e268478e4602",
   "metadata": {},
   "outputs": [
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Enter a number of table you want to print: 11\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      " 11 * 1 = 11\n",
      " 11 * 2 = 22\n",
      " 11 * 3 = 33\n",
      " 11 * 4 = 44\n",
      " 11 * 5 = 55\n",
      " 11 * 6 = 66\n",
      " 11 * 7 = 77\n",
      " 11 * 8 = 88\n",
      " 11 * 9 = 99\n",
      " 11 * 10 = 110\n",
      " 11 * 11 = 121\n",
      " 11 * 12 = 132\n",
      " 11 * 13 = 143\n",
      " 11 * 14 = 154\n",
      " 11 * 15 = 165\n",
      " 11 * 16 = 176\n",
      " 11 * 17 = 187\n",
      " 11 * 18 = 198\n",
      " 11 * 19 = 209\n",
      " 11 * 20 = 220\n"
     ]
    },
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Do you want to continue?: Press any from below: 1 : No, 2 : Yes 1\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Ok thank you\n"
     ]
    }
   ],
   "source": [
    "# for loop in python\n",
    "\n",
    "#for loop always working in a sequential manner..\n",
    "\n",
    "# for <interactive varible> function/condition/varible:\n",
    "while True:\n",
    "    num = int(input(\"Enter a number of table you want to print:\"))\n",
    "    for i in range(1,21):\n",
    "        print(f\" {num} * {i} = {num*i}\")\n",
    "    rerun=int(input(\"Do you want to continue?: Press any from below: 1 : No, 2 : Yes\"))\n",
    "    if rerun == 1:\n",
    "        print(\"Ok thank you\")\n",
    "        break\n",
    "    elif rerun == 2:\n",
    "        print(\"Ok, Continuing...\")\n",
    "        continue"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 38,
   "id": "ef41b1d9-5a82-406b-bb2e-d0e0e8fe6348",
   "metadata": {},
   "outputs": [],
   "source": [
    "def rafay():\n",
    "    print(\"I am in function!\")\n",
    "def add(num1,num2):\n",
    "    print(num1+num2)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 39,
   "id": "9c4cc7ea-00d5-401b-82b4-d5bb73344be0",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "150\n"
     ]
    }
   ],
   "source": [
    "add(50,100)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 41,
   "id": "8eaa064d-b19e-477a-9daf-faf2568d711d",
   "metadata": {},
   "outputs": [],
   "source": [
    "def avg(num1,num2,num3,num4):\n",
    "    print(f\"This is average {int((num1+num2+num3+num4)/4)}\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 43,
   "id": "68ace361-8979-47ef-b339-c9cade4061ef",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "This is average 35\n"
     ]
    }
   ],
   "source": [
    "avg(20,30,40,50)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 50,
   "id": "5855fdae-4a55-4425-916e-920daa7fee64",
   "metadata": {},
   "outputs": [],
   "source": [
    "def usd(pkr):\n",
    "    print(f\"Your USD to PKR is {pkr*276}\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 51,
   "id": "d6e80333-4a9f-4eac-bc20-a7340898fa00",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Your USD to PKR is 5520\n"
     ]
    }
   ],
   "source": [
    "usd(20)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "fae2b87e-1aaa-4d9b-addf-365d416e60db",
   "metadata": {},
   "outputs": [
    {
     "ename": "SyntaxError",
     "evalue": "invalid syntax (339029056.py, line 2)",
     "output_type": "error",
     "traceback": [
      "  \u001b[36mCell\u001b[39m\u001b[36m \u001b[39m\u001b[32mIn[1]\u001b[39m\u001b[32m, line 2\u001b[39m\n\u001b[31m    \u001b[39m\u001b[31mTher are two types of Modules:\u001b[39m\n         ^\n\u001b[31mSyntaxError\u001b[39m\u001b[31m:\u001b[39m invalid syntax\n"
     ]
    }
   ],
   "source": [
    "# Modules/packages/library in python\n",
    "Ther are two types of Modules:\n",
    "1: Built-in modules\n",
    "2: User defined modules"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "8086df81-fe8a-4af9-bacb-54fbc61de416",
   "metadata": {},
   "outputs": [],
   "source": [
    "def usd(pkr):\n",
    "    print(f\"Your USD to PKR is {pkr*276}\")\n",
    "\n",
    "def dirham(pkr):\n",
    "    print(f\"Your dirham to PKR is {pkr*79}\")\n",
    "\n",
    "def riyal(pkr):\n",
    "    print(f\"Your riyal to PKR is {pkr*81}\")\n",
    "\n",
    "def euro(pkr):\n",
    "    print(f\"Your euro to PKR is {pkr*380}\")\n"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.14.6"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
