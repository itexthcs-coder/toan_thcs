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
def bt_dang4_p4_b5_c9_ds6(self):
    S = random.choice([5, 6, 7, 8, 9])
    k_prod = random.choice([12, 18])
    pairs_S = [(a, b) for a in range(1, 7) for b in range(1, 7) if a + b == S]
    pairs_P = [(a, b) for a in range(1, 7) for b in range(1, 7) if a * b == k_prod and a < b]
    p_prime = random.choice([7, 11, 13])
    noidungcauhoi = (
        'Gieo đồng thời hai con xúc xắc cân đối $6$ mặt (phân biệt con thứ nhất ra $a$ chấm và con thứ hai ra $b$ chấm).\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Liệt kê tất cả các cặp kết quả $(a; b)$ thuận lợi cho sự kiện “Tổng số chấm trên hai con xúc xắc bằng $%d$” và cho biết có bao nhiêu kết quả như vậy.\n'
        '\\item Liệt kê các cặp $(a; b)$ thỏa mãn đồng thời $a \\cdot b = %d$ và $a < b$.\n'
        '\\item Chứng tỏ rằng sự kiện “Tổng số chấm lớn hơn $12$ hoặc tích số chấm bằng $%d$” không bao giờ xảy ra.\n'
        '\\end{enumEX}'
    ) % (S, k_prod, p_prime)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Các cặp $(a; b)$ với $a, b \\in \\{1; 2; 3; 4; 5; 6\\}$ có tổng bằng $%d$ gồm:\\\\\n'
        '%s. Có tất cả $%d$ kết quả thuận lợi.\n'
        '\\item Các cặp $(a; b)$ có $a \\cdot b = %d$ và $a < b$ là: %s (có $%d$ cặp).\n'
        '\\item Vì mỗi mặt xúc xắc có tối đa $6$ chấm nên $a + b \\le 6 + 6 = 12$, không thể xảy ra $a + b > 12$.\\\\\n'
        'Mặt khác, $%d$ là số nguyên tố lớn hơn $6$ nên không thể phân tích thành tích của hai số tự nhiên $a, b$ đều nằm từ $1$ đến $6$.\\\\\n'
        'Vậy sự kiện đã nêu không bao giờ xảy ra.\n'
        '\\end{enumEX}'
    ) % (
        S, ', '.join('(%d; %d)' % p for p in pairs_S), len(pairs_S),
        k_prod, ', '.join('(%d; %d)' % p for p in pairs_P), len(pairs_P),
        p_prime
    )
    return _p4_wrap(noidungcauhoi, loigiai)
