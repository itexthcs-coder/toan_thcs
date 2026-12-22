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


def bt_dang18_p2_b1_c8_ds9(self):
    roman = ['I', 'II', 'III', 'IV', 'V']
    n = random.choice([3, 4, 5])
    toas = roman[:n]
    toas_str = ', '.join(toas)
    n_perm = math.factorial(n)
    n_pow = n ** n
    n_sq = n * n
    n_sub = math.factorial(n - 1)
    target_toa = random.choice(toas)
    other_toas = ', '.join(t for t in toas if t != target_toa)

    perm_expr = ' \\cdot '.join(str(i) for i in range(n, 0, -1))
    pow_expr = ' \\cdot '.join([str(n)] * n)

    noidungcauhoi = (
        'Một tàu hỏa có $%s$ toa khách đánh số $%s$. Tại một nhà ga có $%s$ hành khách đứng chờ tàu. '
        'Mỗi hành khách bước lên ngẫu nhiên một toa tàu sao cho mỗi toa có đúng $1$ hành khách bước lên.'
    ) % (n, toas_str, n)

    # Ý 1: Mô tả kết quả
    st_1_d = '\\True ' + ('Mỗi kết quả của phép thử là một cách phân phối $%s$ hành khách vào $%s$ toa $%s$' % (n, n, toas_str))
    st_1_s = ('Không gian mẫu của phép thử chỉ có duy nhất $1$ phần tử vì mỗi toa đều có $1$ người')
    sol_1_d = ('Đúng. $%s$ hành khách khác nhau và $%s$ toa tàu khác nhau nên mỗi hoán vị của $%s$ người là một kết quả phân biệt.' % (n, n, n))
    sol_1_s = ('Sai. Việc hành khách nào lên toa nào tạo ra các kết quả khác nhau.')
    pair_1 = [(st_1_d, sol_1_d), (st_1_s, sol_1_s)]

    # Ý 2: Số phần tử không gian mẫu
    st_2_d = '\\True ' + ('Không gian mẫu của phép thử có $%s$ phần tử' % n_perm)
    st_2_s = ('Không gian mẫu của phép thử có $%s$ phần tử' % n_pow)
    sol_2_d = ('Đúng. Vì điều kiện mỗi toa có đúng $1$ người nên số cách xếp là $%s = %s$ phần tử.' % (perm_expr, n_perm))
    sol_2_s = ('Sai. Do ràng buộc mỗi toa đúng $1$ hành khách nên không gian mẫu chỉ có $%s = %s$ phần tử.' % (perm_expr, n_perm))
    pair_2 = [(st_2_d, sol_2_d), (st_2_s, sol_2_s)]

    # Ý 3: Bỏ điều kiện mỗi toa đúng 1 người
    st_3_d = '\\True ' + ('Nếu bỏ điều kiện mỗi toa có đúng $1$ người (mỗi khách chọn toa tùy ý) thì không gian mẫu có $%s$ phần tử' % n_pow)
    st_3_s = ('Nếu bỏ điều kiện mỗi toa có đúng $1$ người (mỗi khách chọn toa tùy ý) thì không gian mẫu có $%s$ phần tử' % n_sq)
    sol_3_d = ('Đúng. Khi mỗi khách chọn tùy ý $1$ trong $%s$ toa thì số phần tử là $%s = %s$.' % (n, pow_expr, n_pow))
    sol_3_s = ('Sai. Mỗi người có $%s$ lựa chọn độc lập nên không gian mẫu có $%s^{%s} = %s$ phần tử.' % (n, n, n, n_pow))
    pair_3 = [(st_3_d, sol_3_d), (st_3_s, sol_3_s)]

    # Ý 4: Hành khách thứ nhất bước lên toa target_toa
    wrong_sub = n_sub - 1 if n_sub > 2 else 1
    st_4_d = '\\True ' + ('Với điều kiện mỗi toa có đúng $1$ người, số kết quả mà hành khách thứ nhất bước lên toa $%s$ là $%s$' % (target_toa, n_sub))
    st_4_s = ('Với điều kiện mỗi toa có đúng $1$ người, số kết quả mà hành khách thứ nhất bước lên toa $%s$ là $%s$' % (target_toa, wrong_sub))
    sol_4_d = ('Đúng. Khi khách thứ nhất ở toa $%s$, $%s$ khách còn lại xếp vào các toa $%s$ có $%s$ cách.' % (target_toa, n - 1, other_toas, n_sub))
    sol_4_s = ('Sai. $%s$ hành khách còn lại có thể sắp xếp vào $%s$ toa còn lại ($%s$) nên có $%s$ kết quả.' % (n - 1, n - 1, other_toas, n_sub))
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
