def learn_theta(data, colors):
    '''
    Finds theta that is larger than all blue and less than all red.
    '''
    # TODO: Implement the learn_theta function
    blue_max = float('-inf')

    for i in range(len(data)):
        if colors[i] == 'blue':
            if data[i] >= blue_max:
                blue_max = data[i]
    
    return blue_max


def compute_ell(data, colors, theta):
    '''
    Computes the loss function L(theta) for a given theta.
    '''
    # TODO: Implement the compute_ell function
    return None


def minimize_ell(data, colors):
    '''
    Finds theta that minimizes the loss function L(theta) using quadratic time complexity.
    '''
    # TODO: Implement the minimize_ell function
    return None


def minimize_ell_sorted(data, colors):
    '''
    Finds theta that minimizes the loss function L(theta) in linear time.
    '''
    # TODO: Implement the minimize_ell_sorted function
    return None

