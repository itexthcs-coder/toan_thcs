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

def bt_dang1_p2_b1_c8_ds7(self):
    # Dạng 1: Phân loại bốn biến cố số học kết hợp trên tập hợp số tự nhiên
    pools = [
        [2, 3, 4, 5, 6, 9],
        [2, 4, 5, 7, 8, 9],
        [3, 4, 6, 7, 8, 9],
        [2, 3, 5, 6, 8, 10],
    ]
    S = random.choice(pools)
    d = random.choice([2, 3])
    mx = max(S)
    noidungcauhoi = ('Chọn ngẫu nhiên một số $x$ từ tập hợp $S = %s$. Xét tính đúng, sai của các phát biểu sau:' % fmt_set(S))

    # Ý 1: "x là số nguyên tố hoặc số chẵn"
    b1 = [is_prime(v) or (v % 2 == 0) for v in S]
    t1 = classify_ev(b1)
    nb_da_1_d = '\\True Biến cố "$x$ là số nguyên tố hoặc là số chẵn" là biến cố %s' % t1
    wrong_t1 = 'chắc chắn' if t1 != 'chắc chắn' else 'ngẫu nhiên'
    nb_da_1_s = 'Biến cố "$x$ là số nguyên tố hoặc là số chẵn" là biến cố %s' % wrong_t1
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('Trong tập hợp $S = %s$, kiểm tra điều kiện "$x$ là số nguyên tố hoặc là số chẵn" cho từng phần tử, ta kết luận đây là biến cố %s.' % (fmt_set(S), t1))

    # Ý 2: "x là số chính phương"
    b2 = [is_square(v) for v in S]
    t2 = classify_ev(b2)
    th_da_1_d = '\\True Biến cố "$x$ là số chính phương" là biến cố %s' % t2
    wrong_t2 = 'không thể' if t2 != 'không thể' else 'ngẫu nhiên'
    th_da_1_s = 'Biến cố "$x$ là số chính phương" là biến cố %s' % wrong_t2
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    sq_vals = [v for v in S if is_square(v)]
    if sq_vals:
        loigiai_th_1 = ('Trong $S = %s$ có số chính phương là $%s$ và có số không phải chính phương nên đây là biến cố %s.' % (fmt_set(S), sq_vals[0], t2))
    else:
        loigiai_th_1 = ('Trong $S = %s$ không có số chính phương nào nên đây là biến cố %s.' % (fmt_set(S), t2))

    # Ý 3: "x lớn hơn mx" -> không thể
    vd_da_1_d = '\\True Biến cố "$x > %s$" là biến cố không thể' % mx
    vd_da_1_s = 'Biến cố "$x > %s$" là biến cố ngẫu nhiên' % mx
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ('Số lớn nhất trong $S$ là $%s$ nên không bao giờ chọn được $x > %s$, do đó biến cố này là biến cố không thể.' % (mx, mx))

    # Ý 4: "x là số nguyên tố và chia hết cho d" -> chỉ xảy ra nếu d thuộc S (vì d là 2 hoặc 3)
    b4 = [is_prime(v) and (v % d == 0) for v in S]
    t4 = classify_ev(b4)
    vdc_da_1_d = '\\True Biến cố "$x$ vừa là số nguyên tố vừa chia hết cho $%s$" là biến cố %s' % (d, t4)
    wrong_t4 = 'không thể' if t4 != 'không thể' else 'ngẫu nhiên'
    vdc_da_1_s = 'Biến cố "$x$ vừa là số nguyên tố vừa chia hết cho $%s$" là biến cố %s' % (d, wrong_t4)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ('Số vừa nguyên tố vừa chia hết cho $%s$ chỉ có thể là $%s$. Kiểm tra $%s$ có thuộc $S = %s$ hay không, ta thấy đây là biến cố %s.' % (d, d, d, fmt_set(S), t4))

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
