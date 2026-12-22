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


def bt_dang13_p4_b1_c8_ds9(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        # Dạng 13: Rút 2 tấm thẻ từ 1..n không hoàn lại và liệt kê kết quả thỏa mãn điều kiện toán học
        n = random.choice([4, 5, 6, 7])
        cards = list(range(1, n + 1))
        cards_str = '; '.join(str(c) for c in cards)
        omega = [(a, b) for a in cards for b in cards if a != b]
        n_omega = len(omega)

        cond_type = random.choice(['sum', 'diff', 'prod'])
        if cond_type == 'sum':
            target = random.choice([n, n + 1, n + 2])
            matched = [(a, b) for a, b in omega if a + b == target]
            cond_tex = 'a + b = %s' % target
            extra_note = ''
            if target % 2 == 0 and 1 <= target // 2 <= n:
                half = target // 2
                extra_note = ' (lưu ý cặp $(%s, %s)$ không thuộc không gian mẫu vì $a \\neq b$)' % (half, half)
        elif cond_type == 'diff':
            diff_val = random.choice([2, 3])
            matched = [(a, b) for a, b in omega if abs(a - b) == diff_val]
            cond_tex = '|a - b| = %s' % diff_val
            extra_note = ''
        else:
            prod_choices = [6]
            if n >= 6:
                prod_choices.append(12)
            if n >= 4:
                prod_choices.append(4)
            prod_val = random.choice(prod_choices)
            matched = [(a, b) for a, b in omega if a * b == prod_val]
            cond_tex = 'a \\cdot b = %s' % prod_val
            extra_note = ''
            root = int(round(prod_val ** 0.5))
            if root * root == prod_val:
                extra_note = ' (lưu ý cặp $(%s, %s)$ không thuộc không gian mẫu vì $a \\neq b$)' % (root, root)

        matched_str = '; '.join('(%s, %s)' % (a, b) for a, b in matched)

        noidungcauhoi = (
            'Một hộp đựng $%s$ tấm thẻ ghi các số $%s$. Rút ngẫu nhiên lần lượt hai tấm thẻ từ hộp, '
            'tấm thẻ rút ra lần đầu không trả lại vào hộp. Quan sát cặp số $(a, b)$ lần lượt là số ghi trên tấm thẻ rút ra lần thứ nhất và lần thứ hai.\\\\\n'
            'a) Không gian mẫu $\\Omega$ của phép thử có bao nhiêu phần tử? Giải thích cách tính.\\\\\n'
            'b) Liệt kê tất cả các phần tử $(a, b)$ của không gian mẫu thỏa mãn điều kiện $%s$.'
        ) % (n, cards_str, cond_tex)

        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Lần rút thứ nhất có $%s$ cách chọn thẻ ($a \\in \\{%s\\}$). Vì tấm thẻ rút ra lần đầu không trả lại vào hộp nên lần rút thứ hai chỉ còn $%s$ cách chọn thẻ ($b \\neq a$).\\\\\n'
            'Do đó không gian mẫu $\\Omega$ có $%s \\cdot %s = %s$ phần tử.\n'
            '\\item Các cặp số $(a, b)$ thuộc không gian mẫu thỏa mãn $%s$ và $a \\neq b$ là: $%s$%s. Vậy có $%s$ kết quả thỏa mãn.\n'
            '\\end{enumEX}'
        ) % (n, cards_str, n - 1, n, n - 1, n_omega, cond_tex, matched_str, extra_note, len(matched))

    # Xuất câu hỏi với đáp án và lời giải
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
