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


def bt_dang4_p4_b6_c8_hh6(self):
    mode = random.choice(['vuong', 'bet'])
    if mode == 'vuong':
        k = random.choice([2, 4, 5, 8])
        small = 90 // (k + 1)
        big = 90 - small
        base_txt = 'một góc vuông ($90^\\circ$)'
        base_deg = 90
    else:
        k = random.choice([2, 3, 4, 5, 8])
        small = 180 // (k + 1)
        big = 180 - small
        base_txt = 'một góc bẹt ($180^\\circ$)'
        base_deg = 180
    g1, g2 = random.sample(['xOy', 'mAn', 'pIq', 'aOb'], 2)
    kind_big = 'góc nhọn' if big < 90 else 'góc tù'
    noidungcauhoi = (
        'Cho hai góc $\\widehat{%s}$ và $\\widehat{%s}$ có tổng số đo bằng số đo của %s, đồng thời số đo góc $\\widehat{%s}$ gấp $%d$ lần số đo góc $\\widehat{%s}$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số đo của mỗi góc $\\widehat{%s}$ và $\\widehat{%s}$.\n'
        '\\item Phân loại từng góc vừa tìm được và tính hiệu số đo giữa hai góc đó.\n'
        '\\end{enumEX}'
    ) % (g1, g2, base_txt, g1, k, g2, g1, g2)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $\\widehat{%s} = %d \\cdot \\widehat{%s}$ nên tổng số đo hai góc ứng với $%d + 1 = %d$ lần số đo góc $\\widehat{%s}$.\\\\\n'
        'Số đo góc $\\widehat{%s}$ là: $%d^\\circ : %d = %d^\\circ$.\\\\\n'
        'Số đo góc $\\widehat{%s}$ là: $%d^\\circ - %d^\\circ = %d^\\circ$.\n'
        '\\item Vì $0^\\circ < %d^\\circ < 90^\\circ$ nên $\\widehat{%s}$ là góc nhọn; vì $\\widehat{%s} = %d^\\circ$ nên $\\widehat{%s}$ là %s.\\\\\n'
        'Hiệu số đo giữa hai góc là: $%d^\\circ - %d^\\circ = %d^\\circ$.\n'
        '\\end{enumEX}'
    ) % (g1, k, g2, k, k + 1, g2, g2, base_deg, k + 1, small, g1, base_deg, small, big, small, g2, g1, big, g1, kind_big, big, small, big - small)
    return _p4_wrap(noidungcauhoi, loigiai)
