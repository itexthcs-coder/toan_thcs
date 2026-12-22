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


def bt_dang11_p2_b1_c8_ds9(self):
    n = random.choice([4, 5, 6, 7])
    cards = list(range(1, n + 1))
    cards_str = '; '.join(str(c) for c in cards)
    omega = [(a, b) for a in cards for b in cards if a != b]
    n_omega = len(omega)
    wrong_omega = n * n

    noidungcauhoi = (
        'Một hộp đựng $%s$ tấm thẻ được đánh số $%s$. Rút ngẫu nhiên lần lượt hai tấm thẻ từ hộp, '
        'tấm thẻ rút ra lần đầu không trả lại vào hộp. Quan sát hai số ghi trên hai tấm thẻ rút ra theo thứ tự $(a, b)$.'
    ) % (n, cards_str)

    # Ý 1: Kích thước không gian mẫu
    st_1_d = '\\True ' + ('Không gian mẫu $\\Omega$ của phép thử có $%s$ phần tử' % n_omega)
    st_1_s = ('Không gian mẫu $\\Omega$ của phép thử có $%s$ phần tử' % wrong_omega)
    sol_1_d = ('Đúng. Lần $1$ có $%s$ cách rút, lần $2$ có $%s$ cách rút (do không hoàn lại) nên không gian mẫu có $%s \\cdot %s = %s$ phần tử.' % (n, n - 1, n, n - 1, n_omega))
    sol_1_s = ('Sai. Vì không trả lại thẻ nên không gian mẫu có $%s \\cdot %s = %s$ phần tử.' % (n, n - 1, n_omega))
    pair_1 = [(st_1_d, sol_1_d), (st_1_s, sol_1_s)]

    # Ý 2: Tổng hai số bằng S
    target_sum = random.choice([n, n + 1, n + 2])
    sum_pairs = [(a, b) for a, b in omega if a + b == target_sum]
    cnt_sum = len(sum_pairs)
    wrong_sum = cnt_sum + 1 if cnt_sum % 2 == 1 else max(1, cnt_sum // 2)
    if wrong_sum == cnt_sum:
        wrong_sum = cnt_sum + 2
    sum_list_str = '; '.join('(%s, %s)' % (a, b) for a, b in sum_pairs)
    st_2_d = '\\True ' + ('Số kết quả mà tổng hai số ghi trên hai tấm thẻ bằng $%s$ là $%s$' % (target_sum, cnt_sum))
    st_2_s = ('Số kết quả mà tổng hai số ghi trên hai tấm thẻ bằng $%s$ là $%s$' % (target_sum, wrong_sum))
    sol_2_d = ('Đúng. Các cặp có thứ tự thỏa mãn $a + b = %s$ và $a \\neq b$ là %s, gồm $%s$ kết quả.' % (target_sum, sum_list_str, cnt_sum))
    sol_2_s = ('Sai. Các cặp có thứ tự thỏa mãn $a + b = %s$ và $a \\neq b$ là %s, gồm $%s$ kết quả.' % (target_sum, sum_list_str, cnt_sum))
    pair_2 = [(st_2_d, sol_2_d), (st_2_s, sol_2_s)]

    # Ý 3: Cả hai tấm thẻ đều ghi số lẻ hoặc đều ghi số chẵn
    parity = random.choice(['lẻ', 'chẵn'])
    if parity == 'lẻ':
        par_nums = [x for x in cards if x % 2 == 1]
    else:
        par_nums = [x for x in cards if x % 2 == 0]
    k_par = len(par_nums)
    par_pairs = [(a, b) for a, b in omega if a in par_nums and b in par_nums]
    cnt_par = len(par_pairs)
    wrong_par = k_par * k_par
    if wrong_par == cnt_par:
        wrong_par = cnt_par + 2
    par_nums_str = '; '.join(str(x) for x in par_nums)
    st_3_d = '\\True ' + ('Số kết quả mà cả hai tấm thẻ rút ra đều ghi số %s là $%s$' % (parity, cnt_par))
    st_3_s = ('Số kết quả mà cả hai tấm thẻ rút ra đều ghi số %s là $%s$' % (parity, wrong_par))
    sol_3_d = ('Đúng. Có $%s$ số %s là $%s$. Rút $2$ thẻ %s khác nhau theo thứ tự có $%s \\cdot %s = %s$ kết quả.' % (k_par, parity, par_nums_str, parity, k_par, k_par - 1, cnt_par))
    sol_3_s = ('Sai. Vì rút không hoàn lại nên hai số %s phải khác nhau, do đó chỉ có $%s \\cdot %s = %s$ kết quả.' % (parity, k_par, k_par - 1, cnt_par))
    pair_3 = [(st_3_d, sol_3_d), (st_3_s, sol_3_s)]

    # Ý 4: Số lần thứ hai lớn hơn (hoặc nhỏ hơn) số lần thứ nhất
    cmp_text = random.choice(['lớn hơn', 'nhỏ hơn'])
    cnt_cmp = n_omega // 2
    wrong_cmp = cnt_cmp - 2 if cnt_cmp > 3 else cnt_cmp + 2
    st_4_d = '\\True ' + ('Số kết quả mà số ở thẻ rút lần thứ hai %s số ở thẻ rút lần thứ nhất là $%s$' % (cmp_text, cnt_cmp))
    st_4_s = ('Số kết quả mà số ở thẻ rút lần thứ hai %s số ở thẻ rút lần thứ nhất là $%s$' % (cmp_text, wrong_cmp))
    sol_4_d = ('Đúng. Trong $%s$ cặp $(a, b)$ với $a \\neq b$, số cặp có $a < b$ bằng số cặp có $a > b$ và bằng $\\dfrac{%s}{2} = %s$.' % (n_omega, n_omega, cnt_cmp))
    sol_4_s = ('Sai. Do tính đối xứng của các cặp $(a, b)$ với $a \\neq b$, số kết quả thỏa mãn là $\\dfrac{%s}{2} = %s$.' % (n_omega, cnt_cmp))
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
