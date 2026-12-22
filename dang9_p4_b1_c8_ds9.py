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


def bt_dang9_p4_b1_c8_ds9(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        # Dạng 9: Chọn 1 con đường từ A đến B (m đường) và 1 con đường từ B đến C (n đường)
        m = random.choice([2, 3, 4])
        n = random.choice([2, 3, 4])
        a_roads = ['a_%s' % i for i in range(1, m + 1)]
        b_roads = ['b_%s' % j for j in range(1, n + 1)]
        a_comma = ', '.join(a_roads)
        b_comma = ', '.join(b_roads)
        a_semi = '; '.join(a_roads)
        b_semi = '; '.join(b_roads)

        col_spec = '|c|' + 'c|' * n
        header = 'Đường $A \\to B$ / Đường $B \\to C$ & ' + ' & '.join('$%s$' % b for b in b_roads) + ' \\\\'
        rows = [header, '\\hline']
        for a_r in a_roads:
            row_cells = ['$%s$' % a_r] + ['$(%s, %s)$' % (a_r, b_r) for b_r in b_roads]
            rows.append(' & '.join(row_cells) + ' \\\\')
            rows.append('\\hline')

        pairs = [(a_r, b_r) for a_r in a_roads for b_r in b_roads]
        omega_str = '; '.join('(%s, %s)' % p for p in pairs)
        total = m * n

        noidungcauhoi = (
            'Từ nhà bạn Nam (điểm $A$) đến hiệu sách (điểm $B$) có $%s$ con đường kí hiệu là $%s$. Từ hiệu sách (điểm $B$) đến trường học (điểm $C$) có $%s$ con đường kí hiệu là $%s$. Bạn Nam chọn ngẫu nhiên một con đường đi từ $A$ đến $B$, sau đó chọn tiếp một con đường đi từ $B$ đến $C$.\\\\\n'
            'a) Mô tả mỗi kết quả của phép thử.\\\\\n'
            'b) Lập bảng liệt kê không gian mẫu $\\Omega$ và tìm số phần tử của không gian mẫu.'
            % (m, a_comma, n, b_comma)
        )
        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Mỗi kết quả của phép thử là một cặp lộ trình $(x, y)$, trong đó $x \\in \\{%s\\}$ là con đường đi từ $A$ đến $B$ và $y \\in \\{%s\\}$ là con đường đi từ $B$ đến $C$.\n'
            '\\item Ta lập bảng hai chiều mô tả không gian mẫu như sau:\\\\\n'
            '\\begin{center}\n'
            '\\begin{tabular}{%s}\n'
            '\\hline\n'
            '%s\n'
            '\\end{tabular}\n'
            '\\end{center}\n'
            'Vậy không gian mẫu là $\\Omega = \\{%s\\}$ và có $%s \\cdot %s = %s$ phần tử.\n'
            '\\end{enumEX}'
            % (a_semi, b_semi, col_spec, '\n'.join(rows), omega_str, m, n, total)
        )

    # Xuất câu hỏi với đáp án và lời giải
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
