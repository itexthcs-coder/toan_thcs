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


def bt_dang6_p4_b1_c8_ds9(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        # Dạng 6: Rút thăm trúng thưởng 2 khách hàng từ N khách hàng (không hoàn lại)
        n_cust = random.choice([3, 4, 5, 6])
        custs = ['A', 'B', 'C', 'D', 'E', 'F'][:n_cust]
        custs_comma = ', '.join(custs)
        custs_semi = '; '.join(custs)
        c1, c2 = random.sample(custs, 2)
        pairs = [(x, y) for x in custs for y in custs if x != y]
        omega_str = '; '.join('(%s, %s)' % (x, y) for x, y in pairs)
        total = n_cust * (n_cust - 1)

        noidungcauhoi = (
            'Một siêu thị điện máy tổ chức bốc thăm tri ân khách hàng để trao $1$ giải Nhất và $1$ giải Nhì cho hai trong số $%s$ khách hàng may mắn là $%s$. Nhân viên viết tên $%s$ khách hàng vào $%s$ lá phiếu bỏ vào hộp, rút ngẫu nhiên một lá phiếu trao giải Nhất (không trả lại vào hộp), sau đó rút tiếp một lá phiếu trao giải Nhì.\\\\\n'
            'a) Giải thích vì sao cặp kết quả $(%s, %s)$ và $(%s, %s)$ là hai phần tử khác nhau trong không gian mẫu.\\\\\n'
            'b) Liệt kê tất cả các phần tử của không gian mẫu $\\Omega$ và tính số phần tử của $\\Omega$.'
            % (n_cust, custs_comma, n_cust, n_cust, c1, c2, c2, c1)
        )
        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Trong cặp kết quả $(x, y)$, phần tử đứng trước $x$ là người nhận giải Nhất và phần tử đứng sau $y$ là người nhận giải Nhì. Cặp $(%s, %s)$ nghĩa là khách hàng $%s$ trúng giải Nhất và $%s$ trúng giải Nhì; còn cặp $(%s, %s)$ nghĩa là $%s$ trúng giải Nhất và $%s$ trúng giải Nhì. Do hai giải thưởng khác nhau nên đây là hai kết quả khác nhau.\n'
            '\\item Vì lá phiếu rút ra lần đầu không trả lại vào hộp nên $x \\neq y$. Liệt kê tất cả các cặp $(x, y)$ với $x, y \\in \\{%s\\}$ và $x \\neq y$:\\\\\n'
            '$\\Omega = \\{%s\\}$.\\\\\n'
            'Vậy không gian mẫu có $%s \\cdot %s = %s$ phần tử.\n'
            '\\end{enumEX}'
            % (c1, c2, c1, c2, c2, c1, c2, c1, custs_semi, omega_str, n_cust, n_cust - 1, total)
        )

    # Xuất câu hỏi với đáp án và lời giải
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
