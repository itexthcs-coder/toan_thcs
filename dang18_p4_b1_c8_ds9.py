# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""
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


def bt_dang18_p4_b1_c8_ds9(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        # Dạng 18: Khóa số 2 vòng xoay gồm các chữ số chọn trước và đếm mã khóa thỏa mãn điều kiện
        digit_sets = [
            [1, 2, 3],
            [2, 4, 6],
            [1, 3, 5],
            [1, 2, 3, 4]
        ]
        digits = random.choice(digit_sets)
        k = len(digits)
        digits_str = '; '.join(str(d) for d in digits)
        omega = [(x, y) for x in digits for y in digits]
        n_omega = len(omega)
        omega_str = '; '.join('(%s, %s)' % (x, y) for x, y in omega)

        cond_mode = random.choice(['le', 'lt', 'ge', 'gt', 'even_sum'])
        if cond_mode == 'le':
            matched = [(x, y) for x, y in omega if x <= y]
            cond_desc = 'chữ số ở vòng thứ nhất nhỏ hơn hoặc bằng chữ số ở vòng thứ hai ($x \\le y$)'
            cond_short = 'x \\le y'
        elif cond_mode == 'lt':
            matched = [(x, y) for x, y in omega if x < y]
            cond_desc = 'chữ số ở vòng thứ nhất nhỏ hơn chữ số ở vòng thứ hai ($x < y$)'
            cond_short = 'x < y'
        elif cond_mode == 'ge':
            matched = [(x, y) for x, y in omega if x >= y]
            cond_desc = 'chữ số ở vòng thứ nhất lớn hơn hoặc bằng chữ số ở vòng thứ hai ($x \\ge y$)'
            cond_short = 'x \\ge y'
        elif cond_mode == 'gt':
            matched = [(x, y) for x, y in omega if x > y]
            cond_desc = 'chữ số ở vòng thứ nhất lớn hơn chữ số ở vòng thứ hai ($x > y$)'
            cond_short = 'x > y'
        else:
            matched = [(x, y) for x, y in omega if (x + y) % 2 == 0]
            cond_desc = 'tổng hai chữ số $x + y$ là số chẵn'
            cond_short = 'x + y \\text{ là số chẵn}'
            if not matched:
                matched = [(x, y) for x, y in omega if x <= y]
                cond_desc = 'chữ số ở vòng thứ nhất nhỏ hơn hoặc bằng chữ số ở vòng thứ hai ($x \\le y$)'
                cond_short = 'x \\le y'
        matched_str = '; '.join('(%s, %s)' % (x, y) for x, y in matched)

        noidungcauhoi = (
            'Một ổ khóa vali mini có $2$ vòng xoay độc lập, trên mỗi vòng xoay có các chữ số $%s$. '
            'Một người xoay ngẫu nhiên cả hai vòng để tạo thành một mã khóa gồm hai chữ số $(x, y)$.\\\\\n'
            'a) Mô tả không gian mẫu $\\Omega$ của phép thử và cho biết $\\Omega$ có bao nhiêu phần tử.\\\\\n'
            'b) Liệt kê các mã khóa trong không gian mẫu mà %s.'
        ) % (digits_str, cond_desc)

        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Mỗi kết quả của phép thử là một cặp chữ số $(x, y)$ với $x, y \\in \\{%s\\}$.\\\\\n'
            'Không gian mẫu là $\\Omega = \\{%s\\}$.\\\\\n'
            'Vậy không gian mẫu có $%s \\cdot %s = %s$ phần tử.\n'
            '\\item Các mã khóa $(x, y) \\in \\Omega$ thỏa mãn $%s$ là: $%s$. Vậy có $%s$ mã khóa thỏa mãn.\n'
            '\\end{enumEX}'
        ) % (digits_str, omega_str, k, k, n_omega, cond_short, matched_str, len(matched))

    # Xuất câu hỏi với đáp án và lời giải
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
