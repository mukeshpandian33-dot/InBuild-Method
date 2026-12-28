const startgame=document.getElementById("startgame")
const selectX=document.getElementById("selectX")
const selectY=document.getElementById("selectY")
const openpage=document.querySelector(".open")
const boardpage=document.querySelector(".boardpage")
const box=document.querySelectorAll(".box")
const resultshow=document.querySelector(".show")
const result=document.querySelector(".result")
const restart=document.querySelector(".restart")

let cuputerpossition=[];
let playerposition=[];


let playercard="X";
let computercard="O"




selectY.addEventListener("click",()=>{
    selectX.classList.remove("selectX")
    selectY.classList.add("selectY")
    playercard="O";
    computercard="X"
})

selectX.addEventListener("click",()=>{
    selectX.classList.add("selectX")
    selectY.classList.remove("selectY")
     playercard="X";
     computercard="O"
})

startgame.addEventListener("click",()=>{
    openpage.classList.add("display")
    boardpage.classList.remove("display")
})

restart.addEventListener("click",()=>{
    result.classList.add("display")
    boardpage.classList.add("display")
    openpage.classList.remove("display")
     box.forEach((element,index)=> {
        element.classList.remove("ColorX","ColorO")
        element.innerText=" ";
     })
    cuputerpossition=[];
    playerposition=[];

})




function boradcreate(){
    let num=0;
    let row=0;
    let board=[]
    let arry=[]
   box.forEach((element,index)=> {
    let val=element.innerText
    if(val=="X"){
        element.classList.add("ColorX")
    }
    else if(val=="O"){
        element.classList.add("ColorO")
    }
    else{
        element.classList.remove("ColorX","ColorO")
    }
    if(num==4){
        row+=1;
        num=0
        arry=[]
    }
    if(val.length==0){
        arry[num]=" ";
    }
    else{
        arry[num]=val;
    }
    
    if(num==3){
        board.push(arry)
    }
    num+=1;
   });
   return board
}


let board=boradcreate()

box.forEach((button,index)=>{
    
    button.addEventListener("click",()=>{

        text=button.innerText

        if (text.length==0){
           
            playerposition.push(index)
            button.innerText=playercard
            if(playerposition.length==5){
                let remo=playerposition.splice(0,1)
                box.forEach((button1,index1)=>{
                    if(remo==index1){
                        button1.innerText=" ";
                    }
                })
            }
            board=boradcreate()
            winnigcheck()
            computerPlay()
            winnigcheck()
        }
        else{

        }
       boradcreate()

    })
})



function computerPlay(){
    let index=Math.floor(Math.random()*16)
    for(let i=0;i<board.length;i++){
        let took=0;
        let target=0;
        let took1=0;
        let target1=0;
        let computertook=0;
        let computerTarget=0;
        let computertook1=0;
        let computerTarget1=0;
        for(let j=0;j<board[i].length;j++){
            if(board[i][j]==playercard){
                took+=1;
            }
            else{
                target=j;
                
            }
            if(took==3){
                index=i*4+target
            }
            if(board[j][i]==playercard){
                console.log(board[j][i]+"board1")
                took1+=1;
            }
            else{
                console.log(board[j][i]+"board2")
                target1=j; 
            }
            if(took1==3){
                index=target1*4+i
                console.log(index+ "jjgjggj")
            }



            if(board[i][j]==computercard){
                computertook1+=1;
            }
            else{
                computerTarget1=j;
                
            }
            if(computertook1==3){
                index=i*4+computerTarget1
                console.log("summa")
            }
            if(board[j][i]==computercard){
                console.log(board[j][i]+"board1")
                computertook+=1;
            }
            else{
                console.log(board[j][i]+"board2")
                computerTarget=j; 
            }
            if(computertook==3){
                index=computerTarget*4+i
                console.log(index+ "computerTarget")
            }


        }

       
    }
    while(true){
    let colselect=index%4
    let rowselct=Math.floor(index/4)
    
    console.log(rowselct)
    console.log(colselect)
    if(board[rowselct][colselect]==" " && board[rowselct][colselect]!=playercard){

            board[rowselct][colselect]=computercard
            box.forEach((element,index1)=>{
                if(index1==index){
                    cuputerpossition.push(index1)
                    console.log(cuputerpossition+" removecondition")
                    if(cuputerpossition.length==5){
                    console.log("removeinside")
                        let remo=cuputerpossition.splice(0,1)
                        box.forEach((button1,index2)=>{
                            if(remo==index2){
                                console.log("remove")
                                button1.innerText=" ";
                            }
                        })
                        board=boradcreate()
                    }
                    
                    element.innerText=computercard;
                    board=boradcreate()
                    // winnigcheck()
                }
            })
        break
    }
    else{
        let find=0;
        
       outerloop: for(let i=0;i<board.length;i++){
            for(let j=0;j<board.length;j++){
                if(board[i][j]==" "){
                    index=i*4+j   
                break outerloop;   


                }
            }
        }
    }
}
}



function winnigcheck(){
    board=boradcreate()
    console.log(board)
    console.log(board[0])
    console.log(board[1])
    console.log(board[2])
    console.log(board[3])
    if((board[0][0]==board[0][1]) && (board[0][1]==board[0][2]) && (board[0][2]==board[0][3]) && (board[0][0]!==" " )){
        if(board[0][0]==playercard){
            resultshow.innerText="Player  Win "
        }
        else{
            resultshow.innerText="Computer  Win"
        }
        result.classList.remove("display")
    }
    if((board[1][0]==board[1][1]) && (board[1][1]==board[1][2]) && (board[1][2]==board[1][3])&& (board[1][0]!==" ") ){
        if(board[1][2]==playercard){
            resultshow.innerText="Player  Win"
        }
        else{
            resultshow.innerText="Computer  Win"
        }
         result.classList.remove("display")
    }
    if((board[2][0]==board[2][1]) && (board[2][1]==board[2][2]) && (board[2][2]==board[2][3])&& (board[2][0]!==" " )){
        if(board[2][1]==playercard){
            resultshow.innerText="Player  Win"
        }
        else{
            resultshow.innerText="Computer  Win"
        }
        result.classList.remove("display")
    }
     if((board[3][0]==board[3][1]) && (board[3][1]==board[3][2]) && (board[3][1]==board[3][3])&& (board[3][0]!==" ") ){

        if(board[0][0]==playercard){
            resultshow.innerText="Player  Win"
        }
        else{
            resultshow.innerText="Computer  Win"
        }
        result.classList.remove("display")
    }
     if((board[0][0]==board[1][0]) &&(board[1][0]==board[2][0]) &&(board[2][0]==board[3][0])&& (board[1][0]!==" " )){
        console.log("abcdefghijklmn")
        if(board[0][0]==playercard){
            resultshow.innerText="Player  Win"
        }
        else{
            resultshow.innerText="Computer  Win"
        }
         result.classList.remove("display")
    }
     if((board[0][1]==board[1][1]) && (board[1][1]==board[2][1]) && (board[2][1]==board[3][1])&& (board[0][1]!==" ") ){
        if(board[0][1]==playercard){
            resultshow.innerText="Player  Win"
        }
        else{
            resultshow.innerText="Computer  Win"
        }
        result.classList.remove("display")
    }
      if((board[0][2]==board[1][2]) && (board[1][2]==board[2][2]) && (board[2][2]==board[3][2])&& (board[0][2]!==" ") ){
        if(board[0][2]==playercard){
            resultshow.innerText="Player  Win"
        }
        else{
            resultshow.innerText="Computer  Win"
        }
         result.classList.remove("display")
    }
      if((board[0][3]==board[1][3]) && (board[1][3]==board[2][3]) && (board[2][3]==board[3][3])&& (board[0][3]!==" ") ){
        if(board[0][3]==playercard){
            resultshow.innerText="Player  Win"
        }
        else{
            resultshow.innerText="Computer  Win"
        }
         result.classList.remove("display")
    }
      if((board[0][0]==board[1][1]) && (board[1][1]==board[2][2]) && (board[2][2]==board[3][3])&& (board[0][0]!==" ") ){
        if(board[0][0]==playercard){
            resultshow.innerText="Player  Win"
        }
        else{
            resultshow.innerText="Computer  Win"
        }
         result.classList.remove("display")
    }
      if((board[0][3]==board[1][2]) && (board[1][2]==board[2][1]) && (board[2][1]==board[3][0])&& (board[0][3]!==" ") ){
        if(board[0][3]==playercard){
            resultshow.innerText="Player  Win"
        }
        else{
            resultshow.innerText="Computer  Win"
        }
         result.classList.remove("display")
    }

}

