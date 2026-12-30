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


def _fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang1_p4_b1_c9_ds6(self):
    p1, p2, p3, p4 = random.sample(range(12, 32), 4)
    noidungcauhoi = (
        'Bảng sau ghi lại thông tin về bốn hình phẳng trong một tài liệu hình học:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|}\n'
        '\\hline\n'
        'Hình & Số cạnh & Tính đối xứng & Chu vi ($\\text{cm}$) \\\\\n'
        '\\hline\n'
        'Tam giác đều & $3$ & Có trục đối xứng & $%d$ \\\\\n'
        '\\hline\n'
        'Hình vuông & $4$ & Có tâm đối xứng & $%d$ \\\\\n'
        '\\hline\n'
        'Hình thang cân & $4$ & Có trục đối xứng & $%d$ \\\\\n'
        '\\hline\n'
        'Hình bình hành & $4$ & Có tâm đối xứng & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hãy phân loại các cột thông tin trong bảng: cột nào là \\textbf{số liệu}, cột nào là dữ liệu \\textbf{không phải là số}? Giải thích rõ.\n'
        '\\item Tính tổng chu vi của các hình có bốn cạnh trong bảng và cho biết hình nào có chu vi lớn nhất.\n'
        '\\end{enumEX}'
    ) % (p1, p2, p3, p4)
    sum_4 = p2 + p3 + p4
    vals = [('Tam giác đều', p1), ('Hình vuông', p2), ('Hình thang cân', p3), ('Hình bình hành', p4)]
    mx_name, mx_val = max(vals, key=lambda t: t[1])
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Phân loại các cột thông tin:\\\\\n'
        '- Cột ``Số cạnh\'\' và cột ``Chu vi\'\' là \\textbf{số liệu} vì các giá trị được biểu diễn bằng số ($3, 4$ và $%d, %d, %d, %d$).\\\\\n'
        '- Cột ``Hình\'\' và cột ``Tính đối xứng\'\' là dữ liệu \\textbf{không phải là số} vì được biểu diễn bằng chữ (tên hình và tính chất đối xứng).\n'
        '\\item Các hình có bốn cạnh trong bảng gồm Hình vuông, Hình thang cân và Hình bình hành.\\\\\n'
        'Tổng chu vi của ba hình đó là: $%d + %d + %d = %d\\text{ (cm)}$.\\\\\n'
        'Trong bốn hình trên, hình có chu vi lớn nhất là %s (với $%d\\text{ cm}$).\n'
        '\\end{enumEX}'
    ) % (p1, p2, p3, p4, p2, p3, p4, sum_4, mx_name, mx_val)
    return _p4_wrap(noidungcauhoi, loigiai)
