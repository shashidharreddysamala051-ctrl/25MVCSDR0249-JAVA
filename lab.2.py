class Student{
    String name;
    int id;
    String branch;
    Student(String n,int i,String b){
        name=n;
        id=i;
        branch=b;
    }
    void display(){
        System.out.println("student name:"+name);
        System.out.println("student id="+id);
        System.out.println("student branch="+branch);
        System.out.println("----------------------");
    }
    public static void main(String[] args){
        Student s1=new Student("prasanna",513,"cse");
        Student s2=new Student("swapna",514,"DS");
        Student s3=new Student("kavya",515,"aiml");
        s1.display();
        s2.display();
        s3.display();
    }
}


3.Develop a BankAccount class with private fields and accessors/mutators that keep the balance non-negative, and write test cases showing that the invariant cannot be broken from outside the class.

PROGRAM:

class BankAccount {
    private double balance;
    BankAccount(double balance) {
        if (balance >= 0) {
            this.balance = balance;
        } else {
            this.balance = 0;
        }
    }
    public double getBalance() {
        return balance;
    }
    public void setBalance(double balance) {
        if (balance >= 0) {
            this.balance = balance;
        } else {
            System.out.println("Invalid balance!");
        }
    }
}
class main{
    public static void main(String[] args) {

        BankAccount b = new BankAccount(4000);
        System.out.println("Initial Balance: " + b.getBalance());
        b.setBalance(3000);
        System.out.println("Updated Balance: " + b.getBalance());
        b.setBalance(-1000);
        System.out.println("Balance: " + b.getBalance());
        b.setBalance(0);
        System.out.println("final Balance: " + b.getBalance());

        //direct access
        // b.balance = -500;
    }
}