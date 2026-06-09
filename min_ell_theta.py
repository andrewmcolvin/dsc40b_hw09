def learn_theta(data, colors):
    '''
    Finds theta that is larger than all blue and less than all red.
    '''
    # TODO: Implement the learn_theta function

    blue_max = float('-inf')

    for i in range(len(data)):
        if colors[i] == 'blue' and data[i] > blue_max:
                blue_max = data[i]
    
    return blue_max


def compute_ell(data, colors, theta):
    '''
    Computes the loss function L(theta) for a given theta.
    '''
    # TODO: Implement the compute_ell function

    loss = 0

    for i in range(len(data)):
        if colors[i] == 'red' and data[i] <= theta:
             loss += 1
        elif colors[i] == 'blue' and data[i] > theta:
             loss += 1

    return float(loss)


def minimize_ell(data, colors):
    '''
    Finds theta that minimizes the loss function L(theta) using quadratic time complexity.
    '''
    # TODO: Implement the minimize_ell function

    theta = data[0]
    min_loss = float('inf')

    for num in data:
        current_loss = compute_ell(data, colors, num)

        if current_loss < min_loss:
            min_loss = current_loss
            theta = num

    return float(theta)


def minimize_ell_sorted(data, colors):
    '''
    Finds theta that minimizes the loss function L(theta) in linear time.
    '''
    # TODO: Implement the minimize_ell_sorted function

    red_lt_theta = 0
    blue_gt_theta = len(data) // 2

    theta = data[0]
    min_loss = float('inf')

    for i in range(len(data)):
        if colors[i] == 'red':
            red_lt_theta += 1
        else:
            blue_gt_theta -= 1

        loss = red_lt_theta + blue_gt_theta

        if loss < min_loss:
            min_loss = loss
            theta = data[i]

    return float(theta)

