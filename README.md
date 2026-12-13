# Automating S3 naming & creation with Python

## The problem 

#### When creating S3 buckets there are certain parameters that the name must abide by as well as being globally unique, at times it can take a few attempts before the name is available. Being able to automate this process is beneficial for streamlining the creation of a bucket by the terminal.

## What I built 

#### 2 python scripts:

S3 Name Generator

-	Uses project_name as a reference for the other python script.
-	Imports the random function to generate a number between 1 and 99.
-	Suffixes the project name with -bucket- and a random 2-digit number.

S3 Bucket Creator

Which has some criteria currently hard coded:

-	The project name for the s3 bucket is “python-test” 
-	The function will run 10 passes (make 10 runs through of attempting names), after this it will end the function with a failure message.

When the user has defined the name of the project in the python script they can run the function in the terminal. The process will look like the above architecture; the python script process will:

1.	Import boto3, generate_bucket_name function & ClientError
2.	Uses boto3 to import generate_bucket_name function from another python script
3.	Stores failed names in a set to avoid any duplicate attempts
4.	Loops the function for 10 passes of creating the name
5.	Skips names that already failed
6.	Creates the S3 bucket using an available name and displays the created bucket
7.	If the name is unavailable a message displays with the unavailable name, adds it to the attempted names set and retries the function
8.	If there is an error in code it prints an error statement
9.	After 10 passes the function stops and displays a failed message.

Ultimately creating an S3 bucket with the name “<project_name>-bucket-<random 2-digit number>

## Decisions I made 

#### The brief was a simpler version of the above:  create a new S3 bucket using CLI by running the random s3 name function.
The function primarily guarantees a working result in one go due to the bucket naming convention: <project name>-bucket-<4-digit random number>.

I used:

-	For loop – to configure the number of passes the function would run if it came across an unavailable name.
-	Sets – to store the values of names already attempted.
-	If statement – so that the stored used values wouldn’t be retried.
-	Try/except – to handle errors

## What broke and how I fixed it 

#### Along the process there were several syntax errors where indentations didn’t match what was expected.
Blocks of code that were in the wrong place, causing the function to not run and create an error message.

## Result 

#### By running the file in the CLI, the outcome either:

-	Creates an S3 bucket on AWS with the project name defined & created in the code
OR
-	After 10 passes it will return a failed message, either requiring a change in the project name or the range of the suffixed number

#### This automates the naming of S3 buckets, meaning that I no longer have to wonder about creating a globally unique name, the function does that for me with the parameters that have been set.

GitHub Repo: https://medium.com/@rwstokes3/automating-globally-unique-s3-buckets-with-python-6a86b8c917a5

LinkedIn: https://www.linkedin.com/in/robert-stokes-cloud/
