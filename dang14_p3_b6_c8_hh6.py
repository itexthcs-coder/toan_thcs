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


def bt_dang14_p3_b6_c8_hh6(self):
    # a, a+d, a+2d, a+3d voi a + (a+3d) = 180 => 2a + 3d = 180 => chon d chan chia het cho 2, sao cho a > 0
    d = random.choice([10, 14, 16, 20, 24, 30, 40])
    # 2a = 180 - 3d => a = 90 - 3d/2
    a1 = 90 - 3 * d // 2
    a2 = a1 + d
    a3 = a1 + 2 * d
    a4 = a1 + 3 * d
    idx_ask, val_ask, name_ask = random.choice([(2, a2, 'thứ hai'), (3, a3, 'thứ ba'), (1, a1, 'nhỏ nhất'), (4, a4, 'lớn nhất')])
    kq_str = str(val_ask)
    noidungcauhoi = ('Cho bốn góc có số đo xếp theo thứ tự tăng dần sao cho hai góc đứng cạnh nhau hơn kém nhau đúng $%d^\\circ$ và tổng số đo của góc nhỏ nhất với góc lớn nhất bằng $180^\\circ$. Hỏi góc %s có số đo bằng bao nhiêu độ?' % (d, name_ask))
    loigiai = ('Gọi số đo góc nhỏ nhất là $a^\\circ$, thì bốn góc lần lượt là $a^\\circ$, $(a + %d)^\\circ$, $(a + %d)^\\circ$, $(a + %d)^\\circ$.\\\\\nTheo đề bài: $a + (a + %d) = 180 \\Rightarrow 2a = %d \\Rightarrow a = %d$.\\\\\nBốn góc lần lượt có số đo là $%d^\\circ$, $%d^\\circ$, $%d^\\circ$, $%d^\\circ$. Vậy góc %s là $%d^\\circ$ (đáp án: $%d$).' % (d, 2 * d, 3 * d, 3 * d, 180 - 3 * d, a1, a1, a2, a3, a4, name_ask, val_ask, val_ask))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
