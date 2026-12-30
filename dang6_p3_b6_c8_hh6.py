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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang6_p3_b6_c8_hh6(self):
    d = random.choice([15, 20, 25, 30, 35])
    # a1 + (a1+d) + (a1+2d) = 180 => 3*a1 + 3*d = 180 => a1 = 60 - d
    a1 = 60 - d
    a2 = 60
    a3 = 60 + d
    ask = random.choice(['small', 'large'])
    if ask == 'small':
        kq_str = str(a1)
        ask_txt = 'góc có số đo nhỏ nhất bằng bao nhiêu độ'
        ans_end = '$%d^\\circ$ (đáp án: $%d$)' % (a1, a1)
    else:
        kq_str = str(a3)
        ask_txt = 'góc có số đo lớn nhất bằng bao nhiêu độ'
        ans_end = '$%d^\\circ$ (đáp án: $%d$)' % (a3, a3)
    noidungcauhoi = ('Chia một góc bẹt thành ba góc có số đo theo thứ tự tăng dần, sao cho góc đứng sau hơn góc đứng trước đúng $%d^\\circ$. Hỏi %s?' % (d, ask_txt))
    loigiai = ('Gọi số đo góc thứ hai (ở giữa) là $x^\\circ$, khi đó ba góc có số đo lần lượt là $(x - %d)^\\circ$, $x^\\circ$ và $(x + %d)^\\circ$.\\\\\nVì tổng ba góc bằng góc bẹt $180^\\circ$ nên: $(x - %d) + x + (x + %d) = 180 \\Rightarrow 3x = 180 \\Rightarrow x = 60$.\\\\\nVậy số đo ba góc lần lượt là $%d^\\circ$, $60^\\circ$, $%d^\\circ$. Kết quả cần tìm là %s.' % (d, d, d, d, a1, a3, ans_end))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
