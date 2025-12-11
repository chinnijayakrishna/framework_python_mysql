# Framework using MySQL Database

import os
import mysql.connector
# import sqlite3
from myTools import *

DATA_FILE = "dbChinni"
# DATA_FILE = "Dmart"
TABLE_NAME = "BillDetail"
MENU_FILE = "menu.cfg"
OBJECT1 = "mart"


class framework:
	def __init__(self):
		self.records = []
		self.fields = []
		self.connectDatabase()
		self.loadFields()
		self.idField = self.fields[0]


	def connectDatabase(self):
		self.connection = mysql.connector.connect(
		# host = "localhost",
    	# user = "root",
    	# password = "Abc1234@",
    	# database = DATA_FILE
		host = "138.68.140.83",
    	user = "Jayakrishna",
    	password = "Jayakrishna@123",
    	database = DATA_FILE
		)

		# self.connection = sqlite3.connect('DATA_FILE')
		self.cursor = self.connection.cursor()

	def showMenu(self):
		while True:
			try:
				self.printMenu()
				self.choice = int(input("Enter your choice: "))
				clearScreen()
				self.operations = [self.create,self.show,self.update,self.delete,self.exit]
				self.operations[self.choice - 1]()
			except (ValueError, IndexError):
				print("Invalid choice. Please try again.")
				pause()

	def printMenu(self):
		with open(MENU_FILE, "r") as fpMenu:
			menuText = fpMenu.read()
			print(menuText)

	def loadFields(self):
		self.cursor.execute(f"DESCRIBE {TABLE_NAME};")
		columnsInfo = self.cursor.fetchall()
		# print(columnsInfo)
		self.fields = [column[0] for column in columnsInfo]
		# print(f"Loaded fields: {self.fields}")

	def create(self):
		# count = int(input("How many records do you want to create? "))
		# for counter in range (count):
		self.record = []
		for field in self.fields:
			value = input(f"Enter {field}: ")
			self.record.append(value)
		self.saveRecordIntoDatabase()
		self.printMessage(self.record[0], "created")
		pause()
		clearScreen()

	def saveRecordIntoDatabase(self):
		placeholders = ", ".join(["%s"] * len(self.fields))
		insertQuery = f"INSERT INTO {TABLE_NAME} VALUES ({placeholders});"
		self.cursor.execute(insertQuery, self.record)
		self.commitChanges()

	def show(self):
		self.cursor.execute(f"SELECT * FROM {TABLE_NAME}")
		self.records = self.cursor.fetchall()
		if not self.records:
			print("No records found.")
		else:
			print("\n--- All Records ---")
			for record in self.records:
			    for field, value in zip(self.fields, record):
			        print(f"{field}: {value}")
			    print("----------------------")
		pause()
		clearScreen()

	# def printCreatedMessage(self, id):
	# 	print(f"{id} created successfully.")

	def update(self):
		self.getRecordId("update")
		if not self.recordId:
			print(f"{self.idField} not found!")
		else:
			print("\nAvailable fields to update:")
			for index, field in enumerate(self.fields[1:], start=1):
				print(f"{index}. {field}")
			try:
				choice = int(input("Enter the number of the field you want to update: "))
				fieldToUpdate = self.fields[choice]  
			except (ValueError, IndexError):
				print("Invalid choice!")
				pause()
				return
			newValue = input(f"Enter new value for {fieldToUpdate}: ")
			updateQuery = f"UPDATE {TABLE_NAME} SET {fieldToUpdate} = %s WHERE {self.idField} = %s"
			self.cursor.execute(updateQuery, (newValue, self.recordId))
			self.commitChanges()
			self.printMessage(self.recordId, "updated")
		pause()
		clearScreen()

	def printMessage(self, id, operation):
		print(f"{id} {operation} successfully.")

	def getRecordId(self, operation):
		idToUpdate = input(f"Enter {self.idField} to {operation}: ")
		searchQuery = f"SELECT * FROM {TABLE_NAME} where {self.idField} = %s"
		self.cursor.execute(searchQuery, (idToUpdate,))
		record = self.cursor.fetchall()
		if not record:
			self.recordId = False
		else:
			self.recordId = idToUpdate

	def delete(self):
		self.getRecordId("delete")
		if not self.recordId:
			print(f"{self.idField} not found!")
		else:
			deleteQuery = f"DELETE FROM {TABLE_NAME} WHERE {self.idField} = %s"
			self.cursor.execute(deleteQuery, (self.recordId,))
			self.commitChanges()
			self.printMessage(self.recordId, "deleted")
		pause()
		clearScreen()

	# def printDeletedMessage(self, id):
	# 	print(f"{id} deleted successfully.")

	def commitChanges(self):
		self.connection.commit()

	# def pause(self):
	# 	os.system("pause")

	# def clearScreen(self):
	# 	os.system("cls")

	def exit(self):
		self.connection.close()
		exit()

OBJECT1 = framework()
OBJECT1	.showMenu()
