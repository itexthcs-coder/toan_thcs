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


def bt_dang17_p4_b1_c8_ds9(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        # Dạng 17: Rút mỗi hộp 1 thẻ từ hai hộp có số đánh khác nhau, xét tính chất so sánh
        box_configs = [
            ([1, 3, 5], [2, 4, 6]),
            ([1, 3, 5, 7], [2, 4, 6]),
            ([1, 3, 5], [2, 4, 6, 8]),
            ([2, 4, 6], [1, 3, 5]),
            ([1, 4, 7], [2, 5, 8]),
            ([1, 2, 5], [2, 3, 6])
        ]
        box1, box2 = random.choice(box_configs)
        n1, n2 = len(box1), len(box2)
        n_omega = n1 * n2
        b1_str = '; '.join(str(x) for x in box1)
        b2_str = '; '.join(str(x) for x in box2)

        col_spec = '|c|' + 'c|' * n2
        header_cells = ' & '.join('$%s$' % b for b in box2)
        rows_tex = []
        for a in box1:
            cells = ' & '.join('$(%s, %s)$' % (a, b) for b in box2)
            rows_tex.append('$%s$ & %s \\\\\n\\hline' % (a, cells))

        table_str = (
            '\\begin{center}\n'
            '\\begin{tabular}{%s}\n'
            '\\hline\n'
            '\\text{Hộp I / Hộp II} & %s \\\\\n'
            '\\hline\n'
            '%s\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (col_spec, header_cells, '\n'.join(rows_tex))

        cond_mode = random.choice(['gt', 'lt', 'sum_div3'])
        omega = [(a, b) for a in box1 for b in box2]
        if cond_mode == 'gt':
            matched = [(a, b) for a, b in omega if a > b]
            cond_tex = 'a > b'
        elif cond_mode == 'lt':
            matched = [(a, b) for a, b in omega if a < b]
            cond_tex = 'a < b'
        else:
            matched = [(a, b) for a, b in omega if (a + b) % 3 == 0]
            cond_tex = 'a + b \\text{ chia hết cho } 3'
        matched_str = '; '.join('(%s, %s)' % (a, b) for a, b in matched)

        noidungcauhoi = (
            'Cho hai hộp kín: Hộp $I$ đựng $%s$ tấm thẻ ghi các số $%s$; Hộp $II$ đựng $%s$ tấm thẻ ghi các số $%s$. '
            'Lấy ngẫu nhiên từ mỗi hộp một tấm thẻ rồi quan sát cặp số $(a, b)$, với $a$ là số rút từ hộp $I$ và $b$ là số rút từ hộp $II$.\\\\\n'
            'a) Lập bảng liệt kê không gian mẫu $\\Omega$ và tính số phần tử của $\\Omega$.\\\\\n'
            'b) Liệt kê các phần tử trong không gian mẫu thỏa mãn điều kiện $%s$.'
        ) % (n1, b1_str, n2, b2_str, cond_tex)

        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Ta lập bảng hai chiều mô tả không gian mẫu của phép thử như sau:\\\\\n'
            '%s\n'
            'Không gian mẫu $\\Omega$ gồm $%s$ ô trong bảng trên, vậy không gian mẫu có $%s \\cdot %s = %s$ phần tử.\n'
            '\\item Quan sát bảng trên, các cặp số $(a, b)$ thỏa mãn $%s$ là: $%s$. Vậy có $%s$ phần tử thỏa mãn điều kiện.\n'
            '\\end{enumEX}'
        ) % (table_str, n_omega, n1, n2, n_omega, cond_tex, matched_str, len(matched))

    # Xuất câu hỏi với đáp án và lời giải
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
