import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D


def bt_dang17_p2_b1_c8_ds9(self):
    box_configs = [
        ([1, 2, 3], [2, 3, 4, 5]),
        ([1, 2, 3, 4], [2, 3, 4, 5]),
        ([1, 2, 3], [1, 2, 3, 4, 5]),
        ([1, 2, 3, 4], [3, 4, 5, 6]),
        ([2, 3, 4], [1, 2, 3, 4]),
        ([2, 3, 4, 5], [3, 4, 5, 6, 7])
    ]
    box1, box2 = random.choice(box_configs)
    n1, n2 = len(box1), len(box2)
    omega = [(a, b) for a in box1 for b in box2]
    n_omega = len(omega)
    b1_str = '; '.join(str(x) for x in box1)
    b2_str = '; '.join(str(x) for x in box2)

    noidungcauhoi = (
        'Cho hai hộp thẻ: Hộp $I$ đựng $%s$ tấm thẻ ghi các số $%s$; Hộp $II$ đựng $%s$ tấm thẻ ghi các số $%s$. '
        'Rút ngẫu nhiên từ mỗi hộp một tấm thẻ rồi quan sát cặp số $(a, b)$ với $a$ là số rút từ hộp $I$, $b$ là số rút từ hộp $II$.'
    ) % (n1, b1_str, n2, b2_str)

    # Ý 1: Số phần tử không gian mẫu
    wrong_omega = n1 + n2
    st_1_d = '\\True ' + ('Không gian mẫu của phép thử có $%s$ phần tử' % n_omega)
    st_1_s = ('Không gian mẫu của phép thử có $%s$ phần tử' % wrong_omega)
    sol_1_d = ('Đúng. Hộp $I$ có $%s$ khả năng, hộp $II$ có $%s$ khả năng nên không gian mẫu có $%s \\cdot %s = %s$ phần tử.' % (n1, n2, n1, n2, n_omega))
    sol_1_s = ('Sai. Ta áp dụng quy tắc nhân: $%s \\cdot %s = %s$ phần tử.' % (n1, n2, n_omega))
    pair_1 = [(st_1_d, sol_1_d), (st_1_s, sol_1_s)]

    # Ý 2: Hai tấm thẻ ghi cùng một số
    same_nums = [x for x in box1 if x in box2]
    cnt_same = len(same_nums)
    wrong_same = 0 if cnt_same > 0 else 1
    same_pairs_str = ' và '.join('(%s, %s)' % (x, x) for x in same_nums)
    same_vals_str = '; '.join(str(x) for x in same_nums)
    st_2_d = '\\True ' + ('Trong không gian mẫu có đúng $%s$ kết quả mà hai tấm thẻ rút ra ghi cùng một số' % cnt_same)
    st_2_s = ('Trong không gian mẫu không có kết quả nào mà hai tấm thẻ ghi cùng một số')
    sol_2_d = ('Đúng. Các số chung của hai hộp là $%s$ nên có $%s$ kết quả trùng số là %s.' % (same_vals_str, cnt_same, same_pairs_str))
    sol_2_s = ('Sai. Vì rút từ hai hộp riêng biệt nên có thể rút được %s, gồm $%s$ kết quả.' % (same_pairs_str, cnt_same))
    pair_2 = [(st_2_d, sol_2_d), (st_2_s, sol_2_s)]

    # Ý 3: Số kết quả thỏa mãn a > b
    gt_pairs = [(a, b) for a, b in omega if a > b]
    cnt_gt = len(gt_pairs)
    wrong_gt = cnt_gt + 2
    gt_str = '; '.join('(%s, %s)' % (a, b) for a, b in gt_pairs)
    st_3_d = '\\True ' + ('Số kết quả trong không gian mẫu mà $a > b$ bằng $%s$' % cnt_gt)
    st_3_s = ('Số kết quả trong không gian mẫu mà $a > b$ bằng $%s$' % wrong_gt)
    sol_3_d = ('Đúng. Với $a \\in \\{%s\\}$ và $b \\in \\{%s\\}$, các cặp thỏa mãn $a > b$ gồm $%s$, tức có $%s$ kết quả.' % (b1_str, b2_str, gt_str, cnt_gt))
    sol_3_s = ('Sai. Chỉ có $%s$ cặp thỏa mãn $a > b$ là $%s$.' % (cnt_gt, gt_str))
    pair_3 = [(st_3_d, sol_3_d), (st_3_s, sol_3_s)]

    # Ý 4: Tổng a + b chẵn hoặc lẻ
    sum_par = random.choice(['chẵn', 'lẻ'])
    if sum_par == 'chẵn':
        par_pairs = [(a, b) for a, b in omega if (a + b) % 2 == 0]
    else:
        par_pairs = [(a, b) for a, b in omega if (a + b) % 2 == 1]
    cnt_par = len(par_pairs)
    wrong_par = cnt_par - 2 if cnt_par > 3 else cnt_par + 2
    par_str = '; '.join('(%s, %s)' % (a, b) for a, b in par_pairs)
    st_4_d = '\\True ' + ('Số kết quả trong không gian mẫu mà tổng $a + b$ là một số %s bằng $%s$' % (sum_par, cnt_par))
    st_4_s = ('Số kết quả trong không gian mẫu mà tổng $a + b$ là một số %s bằng $%s$' % (sum_par, wrong_par))
    sol_4_d = ('Đúng. Các cặp có tổng $a + b$ là số %s gồm $%s$, tổng cộng $%s$ kết quả.' % (sum_par, par_str, cnt_par))
    sol_4_s = ('Sai. Các cặp có tổng %s là $%s$, gồm $%s$ kết quả.' % (sum_par, par_str, cnt_par))
    pair_4 = [(st_4_d, sol_4_d), (st_4_s, sol_4_s)]

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        c1 = random.choice(pair_1)
        c2 = random.choice(pair_2)
        c3 = random.choice(pair_3)
        c4 = random.choice(pair_4)
        answers = [c1[0], c2[0], c3[0], c4[0]]
        if 1 <= count_true_answers(answers) <= 3:
            break

    combined = [c1, c2, c3, c4]
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\choiceTFn \n' +
               '{' + str(shuffled_answers[0]) + '}\n' +
               '{' + str(shuffled_answers[1]) + '}\n' +
               '{' + str(shuffled_answers[2]) + '}\n' +
               '{' + str(shuffled_answers[3]) + '}\n' +
               '\\loigiai{ \n' +
               '\\begin{enumEX}[a)]{1} \n' +
               '\\item ' + str(shuffled_solutions[0]) + '\n' +
               '\\item ' + str(shuffled_solutions[1]) + '\n' +
               '\\item ' + str(shuffled_solutions[2]) + '\n' +
               '\\item ' + str(shuffled_solutions[3]) + '\n' +
               '\\end{enumEX}} \n' +
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
