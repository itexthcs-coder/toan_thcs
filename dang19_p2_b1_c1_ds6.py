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

def bt_dang19_p2_b1_c1_ds6(self):
    # Nhóm học sinh: chọn 7 tên khác nhau
    names_pool = ['An', 'Bình', 'Chi', 'Dũng', 'Hà', 'Khoa', 'Lan', 'Minh', 'Nam', 'Vy']
    picked = random.sample(names_pool, 7)
    # 2 bạn chung, 2 bạn chỉ Toán, 2 bạn chỉ Tin, 1 bạn không tham gia CLB nào
    c1, c2, a1, a2, b1, b2, out_name = picked
    A_list = [a1, c1, a2, c2]
    B_list = [b1, c1, b2, c2]
    s_A = '; '.join('\\text{' + v + '}' for v in A_list)
    s_B = '; '.join('\\text{' + v + '}' for v in B_list)

    noidungcauhoi = ('Trong một nhóm học sinh lớp $6$, gọi $A = \\{\\text{%s}\\}$ là tập hợp các bạn tham gia câu lạc bộ Toán và $B = \\{\\text{%s}\\}$ là tập hợp các bạn tham gia câu lạc bộ Tin học (ngoài ra còn có bạn %s không tham gia câu lạc bộ nào trong hai câu lạc bộ trên).' % (s_A, s_B, out_name))

    list_nb_da_1 = [
        '\\True $\\text{%s} \\in A$ và $\\text{%s} \\notin B$' % (a1, out_name),
        '$\\text{%s} \\in A$ và $\\text{%s} \\in B$' % (out_name, out_name),
    ]
    loigiai_nb_1 = ('Bạn %s nằm trong danh sách CLB Toán nên $\\text{%s} \\in A$; bạn %s không tham gia CLB nào nên $\\text{%s} \\notin B$.' % (a1, a1, out_name, out_name))

    list_th_da_1 = [
        '\\True Tập hợp các bạn tham gia cả hai câu lạc bộ Toán và Tin học là $A \\cap B = \\{\\text{%s}; \\text{%s}\\}$' % (c1, c2),
        'Không có bạn nào tham gia cả hai câu lạc bộ Toán và Tin học',
    ]
    loigiai_th_1 = ('So sánh hai tập hợp $A$ và $B$, hai bạn cùng xuất hiện ở cả hai CLB là %s và %s, nên $A \\cap B = \\{\\text{%s}; \\text{%s}\\}$.' % (c1, c2, c1, c2))

    list_vd_da_1 = [
        '\\True Có đúng $2$ bạn chỉ tham gia câu lạc bộ Toán mà không tham gia câu lạc bộ Tin học là %s và %s' % (a1, a2),
        'Bạn %s chỉ tham gia câu lạc bộ Toán mà không tham gia câu lạc bộ Tin học' % c1,
    ]
    loigiai_vd_1 = ('Các bạn thuộc $A$ nhưng không thuộc $B$ là %s và %s ($2$ bạn); còn bạn %s tham gia cả hai CLB.' % (a1, a2, c1))

    list_vdc_da_1 = [
        '\\True Trong nhóm học sinh đó có tất cả $6$ bạn tham gia ít nhất một trong hai câu lạc bộ trên',
        'Tổng số bạn tham gia ít nhất một trong hai câu lạc bộ trên là $8$ bạn',
    ]
    loigiai_vdc_1 = ('Liệt kê không lặp các bạn thuộc $A$ hoặc $B$ gồm: %s, %s, %s, %s, %s, %s — có đúng $6$ bạn (do %s và %s được tính một lần, không cộng trùng $4 + 4 = 8$).' % (a1, a2, c1, c2, b1, b2, c1, c2))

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
