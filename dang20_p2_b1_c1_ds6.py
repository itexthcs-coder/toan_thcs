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

def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def bt_dang20_p2_b1_c1_ds6(self):
    tang = random.choice([2, 3, 4])
    n_rooms = random.choice([10, 12])
    start_num = tang * 100 + 1
    end_num = tang * 100 + n_rooms
    all_rooms = list(range(start_num, end_num + 1))
    even_rooms = [r for r in all_rooms if r % 2 == 0]
    mul3_rooms = [r for r in all_rooms if r % 3 == 0]
    both_rooms = [r for r in all_rooms if r % 6 == 0]
    outside_room = tang * 100 + n_rooms + 2

    noidungcauhoi = ('Tầng %s của một khách sạn có các phòng được đánh số tự nhiên liên tiếp từ $%s$ đến $%s$. Gọi $P$ là tập hợp các phòng mang số chẵn và $Q$ là tập hợp các phòng có số phòng chia hết cho $3$ trên tầng này.' % (tang, start_num, end_num))

    list_nb_da_1 = [
        '\\True Có tất cả $%s$ phòng trên tầng %s và phòng số $%s$ không nằm trên tầng này' % (n_rooms, tang, outside_room),
        'Tầng %s có $%s$ phòng' % (tang, n_rooms - 1),
    ]
    loigiai_nb_1 = ('Số phòng từ $%s$ đến $%s$ là $%s - %s + 1 = %s$ phòng. Số $%s > %s$ nên không phải số phòng trên tầng %s.' % (start_num, end_num, end_num, start_num, n_rooms, outside_room, end_num, tang))

    list_th_da_1 = [
        '\\True Tập hợp $P = \\{%s\\}$ có đúng $%s$ phần tử' % ('; '.join(str(v) for v in even_rooms), len(even_rooms)),
        'Số $%s$ là một phần tử của tập hợp $P$' % start_num,
    ]
    loigiai_th_1 = ('Các phòng mang số chẵn từ $%s$ đến $%s$ là $%s$, gồm $%s$ phòng. Số $%s$ là số lẻ nên không thuộc $P$.' % (start_num, end_num, ', '.join(str(v) for v in even_rooms), len(even_rooms), start_num))

    list_vd_da_1 = [
        '\\True Tập hợp $Q$ gồm các phần tử $\\{%s\\}$' % ('; '.join(str(v) for v in mul3_rooms)),
        'Tập hợp $Q$ chỉ có $2$ phần tử',
    ]
    loigiai_vd_1 = ('Các số từ $%s$ đến $%s$ chia hết cho $3$ là $%s$ (gồm $%s$ phần tử).' % (start_num, end_num, ', '.join(str(v) for v in mul3_rooms), len(mul3_rooms)))

    list_vdc_da_1 = [
        '\\True Tập hợp các phòng vừa mang số chẵn vừa chia hết cho $3$ là $P \\cap Q = \\{%s\\}$' % ('; '.join(str(v) for v in both_rooms)),
        'Hai tập hợp $P$ và $Q$ không có phòng nào chung',
    ]
    loigiai_vdc_1 = ('Số phòng vừa thuộc $P$ (chẵn) vừa thuộc $Q$ (chia hết cho $3$) gồm $%s$, nên $P \\cap Q = \\{%s\\}$.' % (', '.join(str(v) for v in both_rooms), '; '.join(str(v) for v in both_rooms)))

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

    content = (
        '\\begin{minipage}{\\textwidth} \n'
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
        '\\end{ex}\n \\end{minipage}\n\n'
    )
    return content
