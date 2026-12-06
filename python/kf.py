import numpy as np   

def kalman_1d(z,u,Q,R,x0,p0):
  
    P_est = np.zeros(len(z))
    P_est[0] = p0
    
    x_est = np.zeros(len(z)) 
    x_est[0] = x0    
    x_pred = np.zeros(len(z))
    x_pred[0] = x0

    P_pred = np.zeros(len(z))
    P_pred[0] = p0

    K_est = np.zeros(len(z))
    K_est[0] = P_pred[0]/(P_pred[0]+R) 

    for i in range(1,len(z)):
        
        x_pred[i]= x_est[i-1] + u
        P_pred[i] = P_est[i -1] + Q
        
        K_est[i] = P_pred[i]/ (P_pred[i] + R)
       
        x_est[i]= x_pred[i] + K_est[i] * (z[i]- x_pred[i])
        P_est[i] = (1-K_est[i])*P_pred[i]
       

        

    return x_est,P_est,K_est