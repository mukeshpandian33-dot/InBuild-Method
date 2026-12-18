class MyCollection{


    myLength(){
        let num=0;
        for(let i of this.string){
            num+=1;
        }
        console.log(num)
        return num
    }
}


class MyArray extends MyCollection{
    #array;

   constructor(array){
    super();
     this.#array=array;
   }

   getArray(){
    return this.#array;
   }

    myAt(index){
    if(index<0){
      index=index+this.#array.length
    }
    return this.#array[index]
    }

    myFindIndex(consition){
        try{
            for(let i=0;i<this.#array.length;i++){
                if(consition(this.#array[i])){
                    return i
                }
            }
            return -1;
        }
        catch{
             return -1;
        }
    }

    myWith(index,value){
        console.log("wjkedhkwh")
        for(let i=0;i<this.#array.length;i++){
            if(i==index){
                this.#array[i]=value;
                return this.#array;
            }
            if(index==undefined){
                if(i==0){
                    this.#array[i]=undefined;
                }
            }
            if(index> this.#array.length){
                this.#array=[];
                return this.#array
            }
        }
        console.log(index)
         return this.#array;
    }


    static myOf(...value){
        return value
    }

    mySome(condition){
        try{
            for(let i=0;i<this.#array.length;i++){
                if(condition(this.#array[i])){
                    return true
                }
            }
            return false
        }
         catch{
             return "condition is not a function"
        }

    }

    myToReversed(){
        let newarray=[];
        let num=0;
        for(let i=this.#array.length-1;i>-1;i--){
            newarray[num]=this.#array[i];
            num++;
        }
        return newarray;
    }

}

const array1=new MyArray([1,28,3,19])

// console.log(array1.myWith())
NewArray=MyArray.myOf(9,0,56,4)
console.log(NewArray)
// console.log(array1.myToReversed())
// console.log(array1.getArray())
// console.log(array1.mySome())





class MyString extends MyCollection{
  constructor(string){
    super();
    this.string=string;
  }

    mySearch(value){
        let check="";
        if(value.length==0){
            return 0;
        }
        for(let i=0;i<this.string.length;i++){
            let num=i;
            for(let j=0;j<value.length;j++){
                check+=this.string[num];
                num+=1;
            }
            if(check==value){
                return i
            }
            check="";
        }
        return -1
    }

    myReplaceAll(first,last){
        let check="";
        let newstr="";
        if(first==null || last==null){
            return this.string
        }
        for(let i=0;i<this.myLength();i++){
            let num=i;
            for(let j=0;j<first.length;j++){
                check+=this.string[num];
                num+=1;
            }
            if(check==first){
                let firstsub=this.#mySubstring(0,i)
                let lastsub=this.#mySubstring(num,this.string.length-num)
                newstr+=firstsub+last+lastsub
                this.string=newstr
                newstr=""
            }
            check="";
        }
        return  this.string
    }


    #mySubstring(index,end){
        let sub="";
        for(let i=index;i<end+index;i++){
            if(this.string[i]!=undefined){
                 sub+=this.string[i];
            }
        }
        return sub
    }

    mySlice(start,times){
        let result="";
        if(times==null){
            times=this.string.length
        }
        if(start<0){
            start=this.string.length+start;
        }
        console.log(this.string.length)
        console.log(start)
        for(let i=start;i<times;i++){
        result+=this.string[i];
        }
        return result
    }

    myRepeat(repeat){
        try{
            if(typeof this.string==string){
                if(repeat>=0){
                    let result="";
                    for(let i=0;i<repeat;i++){
                    result+=this.string
                    }               
                    return result
                }
                else{
                    return "RangeError: Invalid count value";
                }
            }
        }
        catch{
                return "TypeError: mood.repeat is not a function";
            }
    }

    myToUpperCase(){
        try{
            let CapitalLetter="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
            let smallLetter="abcdefghijklmnopqrstuvwxyz"
            let word="";
            let num=0;
            for(let i=0;i<this.string.length;i++){
                num=word.length
                for (let j=0;j<smallLetter.length;j++){
                    if(this.string[i]==smallLetter[j]){
                        word+=CapitalLetter[j]
                    }
                }
                if(word.length==num){
                    word+=this.string[i]
                }
            }
            return word
        }
        catch{
            return "SyntaxError: Invalid or unexpected token";
        }
    }

  
}

let string1=new MyString("Zoho Schools Schools Zoho")
// console.log(string1.mySearch("Schools"))
// console.log(string1.myReplaceAll())
// console.log(string1.mySlice(-2))
let num=55
console.log(num.myRepeat(2))
