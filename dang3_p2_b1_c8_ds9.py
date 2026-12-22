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


def bt_dang3_p2_b1_c8_ds9(self):
    n_child = random.choice([2, 3, 4])
    n_words = {2: 'hai', 3: 'ba', 4: 'bốn'}[n_child]
    bo_words = {2: 'cặp đôi', 3: 'bộ ba', 4: 'bộ bốn'}[n_child]
    vars_list = ['x', 'y', 'z', 't'][:n_child]
    vars_tuple = '(' + ', '.join(vars_list) + ')'
    vars_comma = ', '.join(vars_list)

    total = 2 ** n_child
    wrong_total = 3 if n_child == 2 else 2 * n_child
    prod_expr = ' \\cdot '.join(['2'] * n_child)

    outcomes = list(itertools.product(['T', 'G'], repeat=n_child))
    k_boys = random.randint(1, n_child - 1)
    k_girls = n_child - k_boys
    fav_k_list = ['(' + ', '.join(o) + ')' for o in outcomes if o.count('T') == k_boys]
    fav_k = len(fav_k_list)
    fav_k_str = '; '.join(fav_k_list)
    wrong_k = 1 if fav_k != 1 else 2

    same_t = '(' + ', '.join(['T'] * n_child) + ')'
    same_g = '(' + ', '.join(['G'] * n_child) + ')'
    same_mode = random.choice(['same', 'mixed'])

    noidungcauhoi = (
        'Một cặp vợ chồng dự định sinh %s người con. Quan sát giới tính của %s người con đó theo thứ tự sinh từ con đầu lòng đến con út (kí hiệu $T$ là con trai, $G$ là con gái).'
        % (n_words, n_words)
    )
    # Ý 1
    st_1_d = '\\True Mỗi kết quả của phép thử được biểu diễn bởi một %s $%s$ với $%s \\in \\{T; G\\}$' % (bo_words, vars_tuple, vars_comma)
    st_1_s = 'Mỗi kết quả của phép thử chỉ cần ghi số con trai và số con gái mà không phân biệt thứ tự sinh'
    sol_1_d = 'Đúng. Vì quan sát theo thứ tự sinh từ con đầu lòng đến con út nên mỗi kết quả là %s có thứ tự $%s$.' % (bo_words, vars_tuple)
    ex1 = '(' + ', '.join(['T'] + ['G'] * (n_child - 1)) + ')'
    ex2 = '(' + ', '.join(['G'] * (n_child - 1) + ['T']) + ')'
    sol_1_s = 'Sai. Thứ tự sinh khác nhau tạo ra các kết quả khác nhau, ví dụ $%s$ khác với $%s$.' % (ex1, ex2)
    pair_1 = [(st_1_d, sol_1_d), (st_1_s, sol_1_s)]
    # Ý 2
    st_2_d = '\\True Không gian mẫu của phép thử có $%s$ phần tử' % total
    st_2_s = 'Không gian mẫu của phép thử có $%s$ phần tử' % wrong_total
    sol_2_d = 'Đúng. Mỗi lần sinh có $2$ khả năng ($T$ hoặc $G$) nên với $%s$ người con có $%s = %s$ kết quả.' % (n_child, prod_expr, total)
    sol_2_s = 'Sai. Số phần tử của không gian mẫu là $%s = %s$ phần tử.' % (prod_expr, total)
    pair_2 = [(st_2_d, sol_2_d), (st_2_s, sol_2_s)]
    # Ý 3
    st_3_d = '\\True Trong không gian mẫu có đúng $%s$ kết quả mà gia đình có $%s$ con trai và $%s$ con gái' % (fav_k, k_boys, k_girls)
    st_3_s = 'Trong không gian mẫu chỉ có $%s$ kết quả mà gia đình có $%s$ con trai và $%s$ con gái' % (wrong_k, k_boys, k_girls)
    sol_3_d = 'Đúng. Các kết quả đó là $%s$, gồm $%s$ kết quả.' % (fav_k_str, fav_k)
    sol_3_s = 'Sai. Có $%s$ kết quả thỏa mãn là $%s$.' % (fav_k, fav_k_str)
    pair_3 = [(st_3_d, sol_3_d), (st_3_s, sol_3_s)]
    # Ý 4
    if same_mode == 'same':
        st_4_d = '\\True Trong không gian mẫu có đúng $2$ kết quả mà cả %s người con có cùng giới tính' % n_words
        st_4_s = 'Trong không gian mẫu có $3$ kết quả mà cả %s người con có cùng giới tính' % n_words
        sol_4_d = 'Đúng. Hai kết quả đó là $%s$ (cả %s con trai) và $%s$ (cả %s con gái).' % (same_t, n_words, same_g, n_words)
        sol_4_s = 'Sai. Chỉ có $2$ kết quả cùng giới tính là $%s$ và $%s$.' % (same_t, same_g)
    else:
        n_mixed = total - 2
        wrong_mixed = total - 1
        st_4_d = '\\True Trong không gian mẫu có đúng $%s$ kết quả mà gia đình có cả con trai và con gái' % n_mixed
        st_4_s = 'Trong không gian mẫu có $%s$ kết quả mà gia đình có cả con trai và con gái' % wrong_mixed
        sol_4_d = 'Đúng. Trừ $2$ kết quả cùng giới tính là $%s$ và $%s$, còn lại $%s - 2 = %s$ kết quả có cả con trai và con gái.' % (same_t, same_g, total, n_mixed)
        sol_4_s = 'Sai. Trừ $2$ kết quả $%s$ và $%s$, có $%s - 2 = %s$ kết quả thỏa mãn.' % (same_t, same_g, total, n_mixed)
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

    shuffled_answers_nb = [c1[0]]
    shuffled_solutions_nb = [c1[1]]
    shuffled_answers_th = [c2[0]]
    shuffled_solutions_th = [c2[1]]
    shuffled_answers_vd = [c3[0]]
    shuffled_solutions_vd = [c3[1]]
    shuffled_answers_vdc = [c4[0]]
    shuffled_solutions_vdc = [c4[1]]

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\choiceTFn \n' +
               '{' + str(shuffled_answers_nb[0]) + '}\n' +
               '{' + str(shuffled_answers_th[0]) + '}\n' +
               '{' + str(shuffled_answers_vd[0]) + '}\n' +
               '{' + str(shuffled_answers_vdc[0]) + '}\n' +
               '\\loigiai{ \n' +
               '\\begin{enumEX}[a)]{1} \n' +
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_th[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n' +
               '\\end{enumEX}} \n' +
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
