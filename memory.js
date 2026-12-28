

let icons=["./image/amazon-original.svg",
            "./image/chromecast.svg",
            "./image/cash-app.svg",
            "./image/cart-full.svg",
            "./image/bmw.svg",
            "./image/bluetooth-logo.svg",
            "./image/bike.svg",
            "./image/apple-music.svg",
            "./image/anchor.svg",
            "./image/amazon-pay.svg",
            "./image/lineicons.svg",
            "./image/facebook-line (1).svg",
            "./image/chrome.svg",
            "./image/calculator.svg",
            "./image/bulb-4.svg",
            "./image/brave.svg",
            "./image/angellist.svg",
            "./image/500px.svg"
        ]
let number=[
        "./image/sixteen.svg",
        "./image/fifteen1.svg",
        "./image/fourteen1.svg",
        "./image/thirteen1.svg",
        "./image/twel.svg",
        "./image/eleven1.svg",
        "./image/ten1.svg",
        "./image/nine1.svg",
        "./image/eight1.svg",
        "./image/seven1.svg",
        "./image/six1.svg",
        "./image/five1.svg",
        "./image/four1.svg",
        "./image/one1_1.svg",
        "./image/three1.svg",
        "./image/two.svg"

    ]

let flag=0;
let check=[]
let player1score=0;
let player2score=0
let player3score=0;
let player4score=0
let flag2=0;
let row=0;
let win=0;
let cointype=0;
let count1=document.querySelector(".activeCount").innerText
console.log(count1,"count1")
let indexlist=[];
let playerstart=0;

// take how many players are playing 

document.querySelector(".startgame").addEventListener("click",()=>{
    document.querySelector(".open").classList.add("display")
    document.querySelector(".playBoard").classList.remove("display")
    flag=0;
    flag2=1;
    check=[];
    playerstart=0;
    document.querySelectorAll(".player").forEach(player=>{
        player.classList.remove("current");
    });
    player1score=0;
    player2score=0
    player3score=0;
    player4score=0
    win=0;
    let number=document.querySelector(".activeCount").innerText
     document.querySelector(".player1").classList.add("current")
    createBoard()
    redomimag()
    startgame()
})



// when click new game make the game go back to front page


document.querySelector(".newgame").addEventListener("click",()=>{
    document.querySelector(".open").classList.remove("display")
    document.querySelector(".playBoard").classList.add("display")
})


//toggling the icon or number button



document.querySelectorAll(".selecttheam").forEach(button=>{
    button.addEventListener("click",()=>{
        document.querySelectorAll(".selecttheam").forEach(button1=>{
            button1.classList.remove("active1")
        })
        button.classList.add("active1")
    })
})

createBoard()
redomimag()


// toggling player count button


document.querySelectorAll(".count").forEach(button=>{
    button.addEventListener("click",()=>{
        document.querySelectorAll(".count").forEach(button1=>{
            button1.classList.remove("activeCount")
        })
        button.classList.add("activeCount")
    })
})

document.querySelectorAll(".row").forEach(button=>{
    button.addEventListener("click",()=>{
        document.querySelectorAll(".row").forEach(button1=>{
            button1.classList.remove("activeRow")
        })
        button.classList.add("activeRow")
    })
})


// creating board ===== only creating elements and creating board and placing images in it


function createBoard(){
     console.log("====================================================================")
    indexlist=[]
    row=document.querySelector(".activeRow").innerText;
    row=Number(row[0])
     document.querySelector(".boardBox").innerHTML=""
    document.querySelector(".boardBox").style.gridTemplateColumns=`repeat(${row},100px)`;
    document.querySelector(".boardBox").style.gridTemplateRows=`repeat(${row},100px)`;
    for(let j=0;j<row*row;j++){
        indexlist.push(j)
        let container=document.createElement("div")
        let img=document.createElement("img")
        img.classList.add("imgsize")
        img.classList.add("black")
        container.classList.add("container")
        img.classList.add("box")
        document.querySelector(".boardBox").appendChild(container)
          container.appendChild(img)
    }
     console.log(indexlist,"indexlist")
    //indexlist la 0-16 numbers irukku , elements a add pannum bothe list la numbers a add panranga
    
}

function redomimag(){
    row=document.querySelector(".activeRow").innerText;
     // console.log(row,"row1")
    // row1 is 4x4 or 6x6
    row=Number(row[0])
     // console.log(row,"row2")
    //row2 is 4 or 6
    let i=0;
    let find=0;
    let array=[]
    let possition=[]
     cointype=document.querySelector(".active1").innerText
    while(i<(row*row)){
        let possition1=Math.floor(Math.random()*(row*row))
        if(!possition.includes(possition1)){
            possition.push(possition1)
            i++
        }
    }
    i=0;
    while(i<(possition.length)/2){
        let index1=Math.floor(Math.random()*(possition.length/2))
        if(!array.includes(index1)){
            array.push(index1)
            console.log(array)
            document.querySelectorAll(".imgsize").forEach((element,index)=>{
                        if(index==possition[find] || index==possition[find+1] ){
                            if(cointype=="Icons"){
                                element.setAttribute("src",`${icons[array[i]]}`)
                            }
                            else{
                                element.setAttribute("src",`${number[array[i]]}`)
                            }
                        }
                    })
            find+=2
            i++
        }
         
    }
    document.querySelectorAll(".box").forEach(button=>{
        button.classList.remove("disable")
    })
}


// restarting the game once it finished

 document.querySelector(".Restart").addEventListener("click",()=>{
    player1score=0;
    player2score=0
    player3score=0;
    player4score=0
    win=0;
    flag=0;
    flag2=1;
    check=[];
    playerstart=0;
    document.querySelectorAll(".player").forEach(player=>{
        player.classList.remove("current");
    });
    document.querySelector(".player1").classList.add("current")
     document.querySelector(".result").innerText="";
    document.querySelector(".player1Score").innerText=player1score;
     document.querySelector(".player2Score").innerText=player2score;
    count1=document.querySelector(".activeCount").innerText
    createBoard()
    redomimag()
    startgame()
 })


 //to make a lag while choosing the second card
 const sleep = (ms) => new Promise(resolve => setTimeout(resolve, ms));


 //
// 

 async function startgame(){
            if(flag2==1){
                playerstart+=1
                if(playerstart==1){
                   player()
                }
            }
            if (flag2==2){
                 await computer()
            }
}


//player playing


async function player(){
    document.querySelectorAll(".box").forEach((button,index)=>{
        count1=document.querySelector(".activeCount").innerText
        button.addEventListener("click",(event)=>{
            console.log(flag,"flag from player()")
            console.log(flag2,"from player() flag2","and.  ",flag,"   flag")
            if(flag == flag2+1){
                flag -=1
            }
            console.log(count1,"count1")
            if(flag2==1 && count1>=flag+1){
            // if(flag2==1 && count1==flag+1){
                button.classList.add("disable")
                check.push(button.src)
                button.classList.remove("black")
                button.classList.add("rotate")
                
                check.push(index)
                console.log(check)
                if(check.length==4){
                    checkvalue(check,count1)
                    check=[]
                }
            }
                
        })
    })
}


/// making the bot play

async function computer(){
    console.log(flag2+"which player")

    if(indexlist.length < 2){
        return;
    }
    let first = Math.floor(Math.random() * indexlist.length);
    let second = first;
    while(second === first){
        second = Math.floor(Math.random() * indexlist.length);
    }

    console.log(indexlist+" com")
    console.log(first+". first",second+". sec")

    // Keep the bot's selected cards separate from the human player's check array.
    let botCheck = [];
    let boxes = document.querySelectorAll(".box");
    let selectedIndexes = [indexlist[first], indexlist[second]];

    // Flip the first card, wait for its animation, then flip the second.
    for(let selectedIndex of selectedIndexes){
        let button1 = boxes[selectedIndex];

        if(!button1){
            continue;
        }

        botCheck.push(button1.src);
        botCheck.push(selectedIndex);

        button1.classList.remove("black");
        button1.classList.add("rotate");
        button1.classList.add("disable");

        await sleep(500);
    }

    if(botCheck.length === 4){
        console.log(flag2," from computer()");
        await checkvalue(botCheck,count1);
    }
}


// ======== checking both the cards and adding points to them

async function checkvalue(check,count1){
                await sleep(600)
                 console.log("======================================================")
                //removing the value from the index list so that the value wont repeat
                console.log(check,"check")
                if (check.length==4){
                console.log(flag2," flag2 from checkvalue1")
                if(check[0]==check[2]){
                    console.log(flag2," flag2 from checkvalue2")
                    console.log(check+" chechonce")
                    console.log(indexlist.splice(indexlist.indexOf(check[1]),1),"   removing the first value from the list")

                    console.log(indexlist.splice(indexlist.indexOf(check[3]),1),"   removing the second value from the list")
                    console.log(indexlist,"indexlist")
                    //  console.log(indexlist)  [0, 1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
                    if(flag==1){
                        player2score+=1;
                        document.querySelector(".player2Score").innerText=player2score;
                    }
                    else if(flag==0){
                        player1score+=1;
                         document.querySelector(".player1Score").innerText=player1score;
                    }
                    else if(flag==2){
                        player3score+=1;
                         document.querySelector(".player3Score").innerText=player3score;
                    }
                    else if(flag==3){
                        player4score+=1;
                         document.querySelector(".player4Score").innerText=player4score;
                    }
                    win+=1
                    console.log(flag2,"f2 from checkvalue")
                    // flag = 0
                   if(flag2==2){

                    console.log("computer")
                    await computer()

                   }
                   winning()
                }
                else{
                    // Turn the two wrong cards face down before changing turns.
                    document.querySelectorAll(".box").forEach((button1,index1)=>{
                        if(index1==check[1] || index1==check[3]){
                            button1.classList.remove("rotate")
                            button1.classList.remove("disable")
                        }
                    })
                    document.querySelectorAll(".imgsize").forEach((button1,index1)=>{
                        if(index1==check[1] || index1==check[3]){
                            button1.classList.add("black")
                        }
                    })

                    document.querySelectorAll(".player").forEach(button=>{
                            button.classList.remove("current")
                        })
                    if(flag==1){
                        flag=2;
                        document.querySelector(".player3").classList.add("current")
                        if(count1<=2){                 
                            flag2=2;
                            console.log("computerstart")
                          await startgame()
                           console.log("computerfinish")
                            flag2=1;
                        }
                    }
                    else if(flag==0){
                        flag=1;
                        document.querySelector(".player2").classList.add("current")
                        if(count1<=1){
                            flag2=2;
                                    console.log("computerstart")
                            await startgame()
                             console.log("computerfinish")
                            flag2=1;
                        }
                    }
                    else if(flag==2){
                        flag=3
                        document.querySelector(".player4").classList.add("current")
                        if(count1<=3){
                            console.log(flag2+". f2jhjhbjgb3")
                            flag2=2
                                    console.log("computerstart")
                           await startgame()
                             console.log("computerfinish")
                            flag2=1;
                        }
                    }
                    else if(flag==3){
                        console.log(flag2+". f2kjhkjhgu3")
                        flag=0;
                        document.querySelector(".player1").classList.add("current")
                    }

                    console.log(flag2," flag2 finding whether it is bot or player")
                    console.log(flag, "flag from checkvalue")
                }
            }
}

async function winning(){
    if(win==(row*row)/2){   
        console.log("win")
    if(player1score>player2score && player1score>player3score && player1score>player4score){
        document.querySelector(".result").innerText="player1 Win"
    }
    else if(player2score>player1score && player2score>player3score  && player2score>player4score){
        document.querySelector(".result").innerText="player2 Win"
    }
    else if(player3score>player2score && player3score>player1score  && player3score>player4score){
        document.querySelector(".result").innerText="player3 Win"
    }
    else if(player4score>player2score && player4score>player1score  && player4score>player1score){
        document.querySelector(".result").innerText="player4 Win"
    }
    else{
        document.querySelector(".result").innerText="Draw"
    }
}
}