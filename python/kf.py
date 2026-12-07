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


def kalman_cv(z, dt, Q, R, X0, P0):
    F_mx = np.array([[1.0, dt], [0.0, 1.0]])
    H_mx = np.array([[1.0,0.0]]) 

    x_est = np.zeros((len(z),2,1))
    x_est[0] = X0
    x_pred = np.copy(x_est)

    P_est = np.zeros((len(z),2,2))
    P_est[0] = P0
    P_pred = np.copy(P_est)

    S_est = np.zeros((len(z),1,1))
    S_est[0] = (H_mx @ P_pred[0]) @ H_mx.T + R
    K_est = np.zeros((len(z),2,1))
    K_est[0] = (P_pred[0] @ H_mx.T) / S_est[0]
    for i in range(1,len(z)):
        x_pred[i] = F_mx @ x_est[i-1]
        P_pred[i] = (F_mx @ P_est[i-1]) @ (F_mx.T) + Q 

        S_est[i] = (H_mx @ P_pred[i]) @ H_mx.T + R
        K_est[i] = (P_pred[i] @ H_mx.T) / S_est[i]

        x_est[i] = x_pred[i]+ K_est[i] @ (z[i] - H_mx @ x_pred[i])
        P_est[i] = (np.eye(2) - K_est[i] @ H_mx) @ P_pred[i]

    return x_est


def kalman_attitude(z, omega, dt, Q, R, X0, P0):
    F = np.array([[1.0,-dt],[0.0,1.0]])
    B = np.array([[dt], [0.0]])
    H = np.array([[1.0,0.0]])
    N = int(len(z))
    
    x_est = np.zeros((N,2,1))
    x_est[0] = X0
    x_pred = np.copy(x_est)
    
    P_est = np.zeros((N,2,2))
    P_est[0] = P0
    P_pred = np.copy(P_est)
    
    S_est = np.zeros((N,1,1))
    S_est[0] = (H @ P_pred[0]) @ H.T + R
    K_est = np.zeros((N,2,1))
    K_est[0] = (P_pred[0] @ H.T) / S_est[0]
    for i in range(1,N):
            x_pred[i] = F @ x_est[i-1] + B * omega[i]
            P_pred[i] = (F @ P_est[i-1]) @ (F.T) + Q 
    
            S_est[i] = (H @ P_pred[i]) @ H.T + R
            K_est[i] = (P_pred[i] @ H.T) / S_est[i]
    
            x_est[i] = x_pred[i]+ K_est[i] @ (z[i] - H @ x_pred[i])
            P_est[i] = (np.eye(2) - K_est[i] @ H) @ P_pred[i]

    
    return x_est
    