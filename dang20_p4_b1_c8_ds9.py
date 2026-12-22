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


def bt_dang20_p4_b1_c8_ds9(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        # Dạng 20: Phép thử rút lần lượt 2 viên bi từ hộp có n_x bi xanh và n_d bi đỏ không hoàn lại
        n_x, n_d = random.choice([(2, 2), (2, 3), (3, 2), (1, 3), (3, 1)])
        cond_same = random.choice([True, False])
        total_balls = n_x + n_d
        total_pairs = total_balls * (total_balls - 1)

        greens = ['X_%s' % i for i in range(1, n_x + 1)]
        reds = ['D_%s' % i for i in range(1, n_d + 1)]
        balls = greens + reds
        greens_str = ', '.join(greens)
        reds_str = ', '.join(reds)
        balls_str = ', '.join(balls)

        pairs = [(b1, b2) for b1 in balls for b2 in balls if b1 != b2]
        omega_str = '; '.join('(%s, %s)' % p for p in pairs)

        if cond_same:
            cond_text = 'hai viên bi lấy ra có cùng màu'
            gg = [(b1, b2) for b1 in greens for b2 in greens if b1 != b2]
            rr = [(b1, b2) for b1 in reds for b2 in reds if b1 != b2]
            fav_count = len(gg) + len(rr)
            detail_lines = []
            if gg:
                detail_lines.append('- Cùng màu xanh: $%s$.' % ('; '.join('(%s, %s)' % p for p in gg)))
            else:
                detail_lines.append('- Cùng màu xanh: không có (vì chỉ có $1$ viên bi xanh).')
            if rr:
                detail_lines.append('- Cùng màu đỏ: $%s$.' % ('; '.join('(%s, %s)' % p for p in rr)))
            else:
                detail_lines.append('- Cùng màu đỏ: không có (vì chỉ có $1$ viên bi đỏ).')
        else:
            cond_text = 'hai viên bi lấy ra khác màu nhau'
            gr = [(b1, b2) for b1 in greens for b2 in reds]
            rg = [(b1, b2) for b1 in reds for b2 in greens]
            fav_count = len(gr) + len(rg)
            detail_lines = [
                '- Viên đầu màu xanh, viên sau màu đỏ: $%s$.' % ('; '.join('(%s, %s)' % p for p in gr)),
                '- Viên đầu màu đỏ, viên sau màu xanh: $%s$.' % ('; '.join('(%s, %s)' % p for p in rg)),
            ]

        noidungcauhoi = (
            'Một hộp kín đựng $%s$ viên bi có cùng kích thước và khối lượng gồm $%s$ viên bi màu xanh được kí hiệu là $%s$ và $%s$ viên bi màu đỏ được kí hiệu là $%s$. Lấy ngẫu nhiên lần lượt hai viên bi từ hộp (viên bi lấy ra lần đầu không trả lại vào hộp).\\\\\n'
            'a) Không gian mẫu $\\Omega$ của phép thử có bao nhiêu phần tử? Hãy liệt kê đầy đủ các phần tử của $\\Omega$.\\\\\n'
            'b) Liệt kê các kết quả trong không gian mẫu mà %s.'
            % (total_balls, n_x, greens_str, n_d, reds_str, cond_text)
        )
        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Lần lấy thứ nhất có $%s$ khả năng ($%s$). Vì viên bi lấy ra không trả lại vào hộp nên lần lấy thứ hai còn $%s$ khả năng khác viên bi đầu. Do đó không gian mẫu $\\Omega$ có $%s \\cdot %s = %s$ phần tử:\\\\\n'
            '$\\Omega = \\{%s\\}$.\n'
            '\\item Các kết quả trong không gian mẫu mà %s gồm:\\\\\n'
            '%s\\\\\n'
            'Vậy có tất cả $%s$ kết quả thỏa mãn điều kiện bài toán.\n'
            '\\end{enumEX}'
            % (total_balls, balls_str, total_balls - 1, total_balls, total_balls - 1, total_pairs, omega_str,
               cond_text, '\\\\\n'.join(detail_lines), fav_count)
        )

    # Xuất câu hỏi với đáp án và lời giải
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
