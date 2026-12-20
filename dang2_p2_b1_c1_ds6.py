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

def bt_dang2_p2_b1_c1_ds6(self):
    n1 = random.randint(2, 12)
    n2 = random.randint(13, 30)

    noidungcauhoi = ('Xét hai tập hợp số tự nhiên $\\mathbb{N}$ và $\\mathbb{N}^*$ cùng các số $0; %s; %s$. Các phát biểu sau đúng hay sai?' % (n1, n2))

    list_nb_da_1 = [
        '\\True $0 \\in \\mathbb{N}$ nhưng $0 \\notin \\mathbb{N}^*$',
        '$0 \\in \\mathbb{N}$ và $0 \\in \\mathbb{N}^*$',
    ]
    loigiai_nb_1 = ('Số $0$ thuộc tập hợp số tự nhiên $\\mathbb{N}$ nhưng $\\mathbb{N}^*$ là tập hợp các số tự nhiên khác $0$ nên $0 \\notin \\mathbb{N}^*$.')

    list_th_da_1 = [
        '\\True Phần tử nhỏ nhất của tập hợp $\\mathbb{N}^*$ là $1$, còn của $\\mathbb{N}$ là $0$',
        'Cả hai tập hợp $\\mathbb{N}$ và $\\mathbb{N}^*$ đều có phần tử nhỏ nhất là $0$',
    ]
    loigiai_th_1 = ('Vì $\\mathbb{N} = \\{0; 1; 2; \\dots\\}$ nên phần tử nhỏ nhất của $\\mathbb{N}$ là $0$; vì $\\mathbb{N}^* = \\{1; 2; 3; \\dots\\}$ nên phần tử nhỏ nhất của $\\mathbb{N}^*$ là $1$.')

    list_vd_da_1 = [
        '\\True Mọi phần tử của $\\mathbb{N}^*$ đều thuộc $\\mathbb{N}$, chẳng hạn $%s \\in \\mathbb{N}^*$ và $%s \\in \\mathbb{N}$' % (n1, n1),
        'Tập hợp $\\mathbb{N}^*$ có chứa phần tử không thuộc $\\mathbb{N}$',
    ]
    loigiai_vd_1 = ('Mọi số tự nhiên khác $0$ đều là số tự nhiên nên mọi phần tử của $\\mathbb{N}^*$ đều thuộc $\\mathbb{N}$ (chẳng hạn $%s \\in \\mathbb{N}^*$ và $%s \\in \\mathbb{N}$).' % (n1, n1))

    list_vdc_da_1 = [
        '\\True Cả $\\mathbb{N}$ và $\\mathbb{N}^*$ đều là tập vô hạn và tập $\\{x \\in \\mathbb{N} \\mid x \\notin \\mathbb{N}^*\\}$ chỉ có đúng $1$ phần tử',
        'Tập hợp $\\{x \\in \\mathbb{N} \\mid x \\notin \\mathbb{N}^*\\}$ không có phần tử nào',
    ]
    loigiai_vdc_1 = ('$\\mathbb{N}$ và $\\mathbb{N}^*$ đều có vô số phần tử (tập vô hạn). Duy nhất số $0$ thuộc $\\mathbb{N}$ mà không thuộc $\\mathbb{N}^*$, nên $\\{x \\in \\mathbb{N} \\mid x \\notin \\mathbb{N}^*\\} = \\{0\\}$ có đúng $1$ phần tử.')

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
