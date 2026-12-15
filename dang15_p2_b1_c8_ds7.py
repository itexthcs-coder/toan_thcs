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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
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
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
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
### CÔNG CỤ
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
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D



def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True

def is_square(n):
    if n < 0:
        return False
    r = int(n ** 0.5)
    return r * r == n

def fmt_set(vals):
    return '\\{' + '; '.join(str(v) for v in vals) + '\\}'

def classify_ev(bools):
    if all(bools):
        return 'chắc chắn'
    if not any(bools):
        return 'không thể'
    return 'ngẫu nhiên'

def bt_dang15_p2_b1_c8_ds7(self):
    # Dạng 15: Phân loại biến cố khi lập số tự nhiên có hai chữ số phân biệt từ tập chữ số
    digits = random.choice([[1, 2, 5], [2, 3, 6], [1, 4, 7]])
    nums = [10 * d1 + d2 for d1 in digits for d2 in digits if d1 != d2]
    noidungcauhoi = ('Từ $3$ chữ số thuộc tập hợp $%s$, lập ngẫu nhiên một số tự nhiên có hai chữ số khác nhau. Xét các khẳng định sau:' % fmt_set(digits))

    # a) Số lập được nhỏ hơn 100 -> chắc chắn
    nb_da_1_d = '\\True Biến cố "Số lập được nhỏ hơn $100$" là biến cố chắc chắn'
    nb_da_1_s = 'Biến cố "Số lập được nhỏ hơn $100$" là biến cố ngẫu nhiên'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('Mọi số tự nhiên có hai chữ số đều nhỏ hơn $100$ nên biến cố này luôn xảy ra (chắc chắn).')

    # b) Chữ số hàng chục giống chữ số hàng đơn vị -> không thể (vì hai chữ số khác nhau)
    th_da_1_d = '\\True Biến cố "Số lập được chia hết cho $11$" là biến cố không thể'
    th_da_1_s = 'Biến cố "Số lập được chia hết cho $11$" là biến cố ngẫu nhiên'
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ('Số có hai chữ số chia hết cho $11$ khi hai chữ số giống nhau; vì đề bài yêu cầu hai chữ số khác nhau nên biến cố này không bao giờ xảy ra.')

    # c) Số lập được lớn hơn 50 -> ngẫu nhiên (check cụ thể)
    thresh = min(nums) + 10
    t_gt = classify_ev([v > thresh for v in nums])
    vd_da_1_d = '\\True Biến cố "Số lập được lớn hơn $%s$" là biến cố %s' % (thresh, t_gt)
    vd_da_1_s = 'Biến cố "Số lập được lớn hơn $%s$" là biến cố chắc chắn' % thresh
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ('Các số lập được là $%s$; trong đó có số nhỏ hơn $%s$ (như $%s$) và số lớn hơn $%s$ (như $%s$), nên đây là biến cố %s.' % (fmt_set(nums), thresh, min(nums), thresh, max(nums), t_gt))

    # d) Số lập được chia hết cho 3 -> nếu digits=[1,2,5]: tổng chữ số là 3, 6, 7 -> {12, 21} chia hết cho 3, {15, 51} chia hết cho 3, {25, 52} không! -> ngẫu nhiên!
    # Với [1, 4, 7]: tổng 1+4=5 (ko), 1+7=8 (ko), 4+7=11 (ko) => không thể!
    t_d3 = classify_ev([v % 3 == 0 for v in nums])
    vdc_da_1_d = '\\True Biến cố "Số lập được chia hết cho $3$" là biến cố %s' % t_d3
    wrong_d3 = 'chắc chắn' if t_d3 != 'chắc chắn' else 'ngẫu nhiên'
    if t_d3 == 'ngẫu nhiên':
        wrong_d3 = 'không thể'
    elif t_d3 == 'không thể':
        wrong_d3 = 'ngẫu nhiên'
    vdc_da_1_s = 'Biến cố "Số lập được chia hết cho $3$" là biến cố %s' % wrong_d3
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ('Kiểm tra tổng các chữ số của các số trong $%s$, ta kết luận biến cố "Số lập được chia hết cho $3$" là biến cố %s.' % (fmt_set(nums), t_d3))

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= count_true_answers(answers) <= 3:
            break

    combined = list(zip([nb_da_1, th_da_1, vd_da_1, vdc_da_1],
                        [loigiai_nb_1, loigiai_th_1, loigiai_vd_1, loigiai_vdc_1]))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers[0]) + '}\n'
               '{' + str(shuffled_answers[1]) + '}\n'
               '{' + str(shuffled_answers[2]) + '}\n'
               '{' + str(shuffled_answers[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions[0]) + '\n'
               '\\item ' + str(shuffled_solutions[1]) + '\n'
               '\\item ' + str(shuffled_solutions[2]) + '\n'
               '\\item ' + str(shuffled_solutions[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
