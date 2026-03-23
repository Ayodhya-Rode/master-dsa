// let arr = [19,23,1,7,98]

// let max = arr[0]

// for(let i = 0; i<arr.length; i++){
//     if(arr[i]>max){
//         max= arr[i]
//     }
// }

// console.log(max);

// let arr = [19,23,1,7,98]

// let min = arr[0]
// console.log(min);

// for(let i =0; i<arr.length; i++){
//     if(arr[i]<min){
//         min = arr[i]
//     }
// }

// console.log(min);


// let max = Math.max(arr[0],arr[1])
// let min = Math.min(arr[0],arr[1])

// for(let i = 2; i<arr.length; i++){
//     if(arr[i]> max){
//         min = max
//         max= arr[i]
//     } else if(arr[i]<max && arr[i] !=max){
//         min = arr[i]
//     }
// }

// console.log(max,min);

// Q. Reverse Array
// A] with extra space

// let arr = [1,2,3,4,5]

// let temp = new Array(arr.length)
// let j = 0

// for(let i = arr.length-1; i>=0; i--){
//     temp[j] = arr[i]
//     j++
// }
// console.log(temp);

//  let arr = [1,2,3,4,5]

// let i = 0,  j = arr.length-1

// while(i!=j){
//     [arr[i], arr[j]] = [arr[j], arr[i]]
//      i++
//      j--
// }

// console.log(arr);

// let arr =  [ 1,0,0,1,1,1,0,1]

// let i =0, j=0

// while(i<arr.length){
//     if(arr[i] == 0){
//         [arr[i], arr[j]] = [arr[j], arr[i]]
//         j++
//     }
//      i++
// }

// console.log(arr);

let arr = [-90,1,8,-3,0,-4,4,5,0]

let i =0, j=0

while( i < arr.length){
    if(arr[i] <=0){
        [arr[i], arr[j]] = [ arr[j], arr[i]]

        j++
    }
    i++
}

console.log(arr);

