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


def bt_dang8_p4_b6_c8_hh6(self):
    g1, g2 = random.sample(['xOy', 'mAn', 'pIq', 'aOb'], 2)
    b = random.choice([30, 35, 40, 45])
    d = random.choice([25, 30, 40])
    a = b + d
    S = a + b
    add_deg = 90 - b + random.choice([10, 15, 20])
    new_b = b + add_deg
    noidungcauhoi = (
        'Cho hai góc $\\widehat{%s}$ và $\\widehat{%s}$ có tổng số đo bằng $%d^\\circ$ và hiệu $\\widehat{%s} - \\widehat{%s} = %d^\\circ$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số đo của mỗi góc $\\widehat{%s}$ và $\\widehat{%s}$, sau đó cho biết mỗi góc thuộc loại góc nào.\n'
        '\\item Nếu tăng số đo của góc $\\widehat{%s}$ thêm $%d^\\circ$ thì ta được một góc mới có số đo bằng bao nhiêu và góc mới đó thuộc loại góc nào?\n'
        '\\end{enumEX}'
    ) % (g1, g2, S, g1, g2, d, g1, g2, g2, add_deg)
    type_a = 'góc nhọn' if a < 90 else ('góc vuông' if a == 90 else 'góc tù')
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Số đo góc $\\widehat{%s}$ là: $(%d^\\circ + %d^\\circ) : 2 = %d^\\circ$.\\\\\n'
        'Số đo góc $\\widehat{%s}$ là: $%d^\\circ - %d^\\circ = %d^\\circ$.\\\\\n'
        'Phân loại: $\\widehat{%s} = %d^\\circ$ là %s; $\\widehat{%s} = %d^\\circ < 90^\\circ$ là góc nhọn.\n'
        '\\item Khi tăng góc $\\widehat{%s}$ thêm $%d^\\circ$, số đo góc mới là: $%d^\\circ + %d^\\circ = %d^\\circ$.\\\\\n'
        'Vì $90^\\circ < %d^\\circ < 180^\\circ$ nên góc mới thu được là góc tù.\n'
        '\\end{enumEX}'
    ) % (g1, S, d, a, g2, S, a, b, g1, a, type_a, g2, b, g2, add_deg, b, add_deg, new_b, new_b)
    return _p4_wrap(noidungcauhoi, loigiai)
