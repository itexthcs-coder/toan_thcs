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


def bt_dang10_p4_b1_c8_ds9(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        # Dạng 10: Chọn ngẫu nhiên 1 ô trong bảng chữ nhật/vuông kích thước m x n
        dims = [(2, 3), (3, 2), (3, 3), (2, 4), (4, 2), (3, 4), (4, 3)]
        rows, cols = random.choice(dims)
        total = rows * cols
        hinh_desc = 'vuông' if rows == cols else 'chữ nhật'
        icons = ['ngôi sao', 'mặt cười', 'trái tim', 'chiếc cúp']
        icon = random.choice(icons)

        row_set = '; '.join(str(i) for i in range(1, rows + 1))
        col_set = '; '.join(str(j) for j in range(1, cols + 1))

        col_spec = '|c|' + 'c|' * cols
        header_cells = ' & '.join('$%s$' % j for j in range(1, cols + 1))
        table_rows = []
        all_pairs = []
        for r_idx in range(1, rows + 1):
            row_cells = []
            for c_idx in range(1, cols + 1):
                pair_str = '(%s, %s)' % (r_idx, c_idx)
                row_cells.append('$%s$' % pair_str)
                all_pairs.append(pair_str)
            table_rows.append('$%s$ & %s \\\\\n\\hline' % (r_idx, ' & '.join(row_cells)))

        table_str = (
            '\\begin{center}\n'
            '\\begin{tabular}{%s}\n'
            '\\hline\n'
            '\\text{Hàng / Cột} & %s \\\\\n'
            '\\hline\n'
            '%s\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (col_spec, header_cells, '\n'.join(table_rows))

        noidungcauhoi = (
            'Cho một bảng ô vuông hình %s kích thước $%s \\times %s$ gồm $%s$ ô vuông nhỏ '
            '(các hàng được đánh số từ $1$ đến $%s$ từ trên xuống dưới, các cột được đánh số từ $1$ đến $%s$ từ trái sang phải). '
            'Máy tính chọn ngẫu nhiên một ô vuông nhỏ trên bảng để hiển thị biểu tượng %s.\\\\\n'
            'a) Kí hiệu tọa độ mỗi ô vuông được chọn như thế nào?\\\\\n'
            'b) Liệt kê tất cả các phần tử của không gian mẫu $\\Omega$ dưới dạng bảng và cho biết số phần tử của $\\Omega$.'
        ) % (hinh_desc, rows, cols, total, rows, cols, icon)

        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Mỗi kết quả của phép thử là một cặp số $(h, c)$, trong đó $h \\in \\{%s\\}$ là chỉ số hàng và $c \\in \\{%s\\}$ là chỉ số cột của ô vuông được chọn.\n'
            '\\item Bảng liệt kê tất cả các phần tử của không gian mẫu $\\Omega$:\\\\\n'
            '%s\n'
            'Không gian mẫu $\\Omega = \\{%s\\}$ có $%s \\cdot %s = %s$ phần tử.\n'
            '\\end{enumEX}'
        ) % (row_set, col_set, table_str, '; '.join(all_pairs), rows, cols, total)

    # Xuất câu hỏi với đáp án và lời giải
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
