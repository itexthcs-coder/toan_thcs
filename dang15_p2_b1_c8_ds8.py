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


def bt_dang15_p2_b1_c8_ds8(self):
    # Dạng 15: Gieo một con xúc xắc cân đối 6 mặt kết hợp tính chất số học
    faces = [1, 2, 3, 4, 5, 6]
    noidungcauhoi = ('Gieo một con xúc xắc cân đối $6$ mặt một lần và quan sát số chấm xuất hiện ở mặt trên.')

    # Ý 1: Ước của k
    k_div = random.choice([4, 6, 8, 10, 12])
    div_list = [x for x in faces if k_div % x == 0]
    cnt_div = len(div_list)
    wrong_div = cnt_div - 1 if cnt_div > 2 else cnt_div + 1
    div_str = '; '.join(str(x) for x in div_list)
    nb_da_1_d = '\\True Biến cố \\textit{``Số chấm xuất hiện là ước của $%s$\'\'} có $%s$ kết quả thuận lợi' % (k_div, cnt_div)
    nb_da_1_s = 'Biến cố \\textit{``Số chấm xuất hiện là ước của $%s$\'\'} có $%s$ kết quả thuận lợi' % (k_div, wrong_div)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('Các mặt của xúc xắc ghi số từ $1$ đến $6$. Các ước của $%s$ trong các mặt đó là $%s$. Vậy có $%s$ kết quả thuận lợi.' % (k_div, div_str, cnt_div))

    # Ý 2: Lớn hơn a và nhỏ hơn b
    a_low, b_high = random.choice([(1, 5), (1, 6), (2, 5), (2, 6), (3, 6)])
    bet_list = [x for x in faces if a_low < x < b_high]
    cnt_bet = len(bet_list)
    wrong_bet = cnt_bet + 1
    bet_str = '; '.join(str(x) for x in bet_list)
    th_da_1_d = '\\True Số kết quả thuận lợi cho biến cố \\textit{``Số chấm xuất hiện lớn hơn $%s$ và nhỏ hơn $%s$\'\'} là $%s$' % (a_low, b_high, cnt_bet)
    th_da_1_s = 'Số kết quả thuận lợi cho biến cố \\textit{``Số chấm xuất hiện lớn hơn $%s$ và nhỏ hơn $%s$\'\'} là $%s$' % (a_low, b_high, wrong_bet)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ('Các số chấm lớn hơn $%s$ và nhỏ hơn $%s$ là $%s$. Vậy có $%s$ kết quả thuận lợi.' % (a_low, b_high, bet_str, cnt_bet))

    # Ý 3: Chia cho d dư r
    mod_cases = [(3, 0), (3, 1), (3, 2), (4, 1), (4, 2)]
    d_mod, r_mod = random.choice(mod_cases)
    mod_list = [x for x in faces if x % d_mod == r_mod]
    cnt_mod = len(mod_list)
    wrong_mod = cnt_mod - 1 if cnt_mod > 1 else cnt_mod + 1
    mod_str = '; '.join(str(x) for x in mod_list)
    vd_da_1_d = '\\True Biến cố \\textit{``Số chấm xuất hiện là số chia cho $%s$ dư $%s$\'\'} có $%s$ kết quả thuận lợi là $%s$' % (d_mod, r_mod, cnt_mod, mod_str)
    vd_da_1_s = 'Biến cố \\textit{``Số chấm xuất hiện là số chia cho $%s$ dư $%s$\'\'} có $%s$ kết quả thuận lợi' % (d_mod, r_mod, wrong_mod)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ('Trong các số từ $1$ đến $6$, các số chia cho $%s$ dư $%s$ là $%s$. Vậy có $%s$ kết quả thuận lợi.' % (d_mod, r_mod, mod_str, cnt_mod))

    # Ý 4: Tính chất số học đặc biệt
    spec_cases = [
        ('là số nguyên tố chẵn', 1, 2, 'Trong các số từ $1$ đến $6$, chỉ có duy nhất số $2$ vừa là số nguyên tố vừa là số chẵn. Vậy có $1$ kết quả thuận lợi.'),
        ('là số nguyên tố lẻ', 2, 3, 'Trong các số từ $1$ đến $6$, các số nguyên tố lẻ là $3; 5$. Vậy có $2$ kết quả thuận lợi.'),
        ('là hợp số', 2, 3, 'Trong các số từ $1$ đến $6$, các hợp số là $4; 6$. Vậy có $2$ kết quả thuận lợi.'),
        ('là số chính phương', 2, 3, 'Trong các số từ $1$ đến $6$, các số chính phương là $1; 4$. Vậy có $2$ kết quả thuận lợi.')
    ]
    sp_desc, sp_true_cnt, sp_false_cnt, loigiai_vdc_1 = random.choice(spec_cases)
    vdc_da_1_d = '\\True Số kết quả thuận lợi cho biến cố \\textit{``Số chấm xuất hiện %s\'\'} là $%s$' % (sp_desc, sp_true_cnt)
    vdc_da_1_s = 'Số kết quả thuận lợi cho biến cố \\textit{``Số chấm xuất hiện %s\'\'} là $%s$' % (sp_desc, sp_false_cnt)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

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
