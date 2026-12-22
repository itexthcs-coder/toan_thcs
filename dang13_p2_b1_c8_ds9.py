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


def bt_dang13_p2_b1_c8_ds9(self):
    digit_sets = [
        [0, 1, 2, 3],
        [0, 1, 2, 5],
        [0, 1, 3, 4],
        [0, 2, 3, 5],
        [0, 1, 2, 3, 4],
        [0, 1, 2, 4, 5],
        [0, 1, 3, 4, 5]
    ]
    digits = random.choice(digit_sets)
    nonzero = [d for d in digits if d != 0]
    digits_str = '; '.join(str(d) for d in digits)
    nonzero_str = '; '.join(str(d) for d in nonzero)
    k = len(digits)
    k_nz = len(nonzero)
    omega = [10 * a + b for a in nonzero for b in digits]
    n_omega = len(omega)
    wrong_omega = k * k

    noidungcauhoi = (
        'Từ $%s$ chữ số $%s$, viết ngẫu nhiên một số tự nhiên có hai chữ số (các chữ số có thể giống nhau).'
    ) % (k, digits_str)

    # Ý 1: Số phần tử không gian mẫu
    min_num = omega[0]
    max_num = omega[-1]
    st_1_d = '\\True ' + ('Không gian mẫu của phép thử gồm các số tự nhiên có hai chữ số lập từ các chữ số đã cho (từ $%s$ đến $%s$) và có $%s$ phần tử' % (min_num, max_num, n_omega))
    st_1_s = ('Không gian mẫu của phép thử gồm các số tự nhiên tạo bởi các chữ số đã cho và có $%s$ phần tử' % wrong_omega)
    sol_1_d = ('Đúng. Chữ số hàng chục có $%s$ cách chọn ($%s$), chữ số hàng đơn vị có $%s$ cách chọn ($%s$) nên có $%s \\cdot %s = %s$ số.' % (k_nz, nonzero_str, k, digits_str, k_nz, k, n_omega))
    sol_1_s = ('Sai. Vì chữ số hàng chục phải khác $0$ nên chỉ có $%s \\cdot %s = %s$ số.' % (k_nz, k, n_omega))
    pair_1 = [(st_1_d, sol_1_d), (st_1_s, sol_1_s)]

    # Ý 2: Số có hai chữ số giống nhau
    same_nums = [11 * a for a in nonzero]
    cnt_same = len(same_nums)
    wrong_same = k
    same_str = '; '.join(str(x) for x in same_nums)
    st_2_d = '\\True ' + ('Trong không gian mẫu có đúng $%s$ số có hai chữ số giống nhau' % cnt_same)
    st_2_s = ('Trong không gian mẫu có đúng $%s$ số có hai chữ số giống nhau' % wrong_same)
    sol_2_d = ('Đúng. Các số đó là $%s$ (số $00$ không phải số có hai chữ số).' % same_str)
    sol_2_s = ('Sai. Chỉ có $%s$ số là $%s$.' % (cnt_same, same_str))
    pair_2 = [(st_2_d, sol_2_d), (st_2_s, sol_2_s)]

    # Ý 3: Số chẵn hoặc số lẻ
    par_choice = random.choice(['chẵn', 'lẻ'])
    if par_choice == 'chẵn':
        par_digits = [d for d in digits if d % 2 == 0]
        par_nums = [x for x in omega if x % 2 == 0]
    else:
        par_digits = [d for d in digits if d % 2 == 1]
        par_nums = [x for x in omega if x % 2 == 1]
    cnt_par = len(par_nums)
    wrong_par = cnt_par + 2 if cnt_par + 2 <= n_omega else cnt_par - 2
    par_digits_str = '; '.join(str(d) for d in par_digits)
    par_nums_str = '; '.join(str(x) for x in par_nums)
    st_3_d = '\\True ' + ('Trong không gian mẫu có đúng $%s$ số %s' % (cnt_par, par_choice))
    st_3_s = ('Trong không gian mẫu có đúng $%s$ số %s' % (wrong_par, par_choice))
    sol_3_d = ('Đúng. Số %s có chữ số hàng đơn vị thuộc $\\{%s\\}$ ($%s$ cách chọn), hàng chục có $%s$ cách chọn ($%s$) nên có $%s \\cdot %s = %s$ số.' % (par_choice, par_digits_str, len(par_digits), k_nz, nonzero_str, k_nz, len(par_digits), cnt_par))
    sol_3_s = ('Sai. Các số %s là $%s$, gồm $%s$ số.' % (par_choice, par_nums_str, cnt_par))
    pair_3 = [(st_3_d, sol_3_d), (st_3_s, sol_3_s)]

    # Ý 4: Số chia hết cho d
    div_options = [3]
    if 5 in digits:
        div_options.append(5)
    div_d = random.choice(div_options)
    div_nums = [x for x in omega if x % div_d == 0]
    cnt_div = len(div_nums)
    wrong_div = cnt_div - 1 if cnt_div > 2 else cnt_div + 2
    div_nums_str = '; '.join(str(x) for x in div_nums)
    st_4_d = '\\True ' + ('Trong không gian mẫu có đúng $%s$ số chia hết cho $%s$' % (cnt_div, div_d))
    st_4_s = ('Trong không gian mẫu có đúng $%s$ số chia hết cho $%s$' % (wrong_div, div_d))
    sol_4_d = ('Đúng. Các số chia hết cho $%s$ trong không gian mẫu là $%s$, gồm $%s$ số.' % (div_d, div_nums_str, cnt_div))
    sol_4_s = ('Sai. Có $%s$ số chia hết cho $%s$ là $%s$.' % (cnt_div, div_d, div_nums_str))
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
