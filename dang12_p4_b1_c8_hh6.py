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


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang12_p4_b1_c8_hh6(self):
    pairs = [(3, 4), (3, 5), (4, 5), (4, 7), (5, 6), (5, 8)]
    a, b = random.choice(pairs)
    S = a + b
    P = a * b
    cand_lines = []
    for x in range(1, S // 2 + 1):
        y = S - x
        cand_lines.append('$(%d; %d)$ có tích $%d \\cdot %d = %d$' % (x, y, x, y, x * y))
    cand_str = '; '.join(cand_lines)
    noidungcauhoi = (
        'Trong mặt phẳng có hai nhóm đường thẳng phân biệt: nhóm thứ nhất gồm $a$ đường thẳng đôi một song song, nhóm thứ hai gồm $b$ đường thẳng đôi một song song ($1 \\le a < b$). Biết rằng mỗi đường thẳng ở nhóm thứ nhất đều cắt mọi đường thẳng ở nhóm thứ hai, tổng số đường thẳng ở cả hai nhóm là $%d$ và tổng số giao điểm tạo thành là $%d$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao tổng số giao điểm của hai nhóm đường thẳng bằng $a \\cdot b$.\n'
        '\\item Tìm số đường thẳng $a$ và $b$ ở mỗi nhóm.\n'
        '\\end{enumEX}'
    ) % (S, P)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Các đường thẳng trong cùng một nhóm song song với nhau nên không có giao điểm nào. Mỗi đường thẳng trong $a$ đường thẳng ở nhóm thứ nhất lần lượt cắt cả $b$ đường thẳng ở nhóm thứ hai tại $b$ giao điểm phân biệt (vì không thể có hai đường thẳng song song cùng cắt một đường thẳng tại cùng một điểm). Do đó tổng số giao điểm tạo thành là $a \\cdot b$.\n'
        '\\item Theo đề bài ta có $a + b = %d$ ($1 \\le a < b$) và $a \\cdot b = %d$.\\\\\n'
        'Thử các cặp số tự nhiên $(a; b)$ thỏa mãn $a + b = %d$ và $a < b$:\\\\\n'
        '%s.\\\\\n'
        'Vậy nhóm thứ nhất có $a = %d$ đường thẳng và nhóm thứ hai có $b = %d$ đường thẳng.\n'
        '\\end{enumEX}'
    ) % (S, P, S, cand_str, a, b)
    return _p4_wrap(noidungcauhoi, loigiai)
