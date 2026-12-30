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


def bt_dang17_p3_b1_c9_ds6(self):
    ss = random.randint(38, 44)
    k = random.choice([2, 3])
    # Lop A va B co tong hoc sinh deo kinh la tot_gl; lop A gap k lan lop B hoac hon k ban
    b_gl = random.randint(6, 10)
    d = random.choice([3, 4, 5])
    a_gl = b_gl + d
    tot_gl = a_gl + b_gl
    no_gl_a = ss - a_gl
    kq_str = str(no_gl_a)
    noidungcauhoi = ('Trong đợt khảo sát học sinh đeo kính của hai lớp $6A$ và $6B$, bạn Quân thống kê được tổng cộng hai lớp có $%d$ bạn đeo kính, trong đó lớp $6A$ có nhiều hơn lớp $6B$ đúng $%d$ bạn đeo kính. Biết sĩ số lớp $6A$ là $%d$ học sinh, hỏi lớp $6A$ có bao nhiêu học sinh \\textbf{không} đeo kính?' % (tot_gl, d, ss))
    loigiai = ('Số học sinh đeo kính của lớp $6A$ là: $(%d + %d) : 2 = %d$ (bạn).\\\\\nSố học sinh không đeo kính của lớp $6A$ là: $%d - %d = %d$ (học sinh).\\\\\nVậy đáp án là $%d$.' % (tot_gl, d, a_gl, ss, a_gl, no_gl_a, no_gl_a))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
