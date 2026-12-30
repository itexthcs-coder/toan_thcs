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


def bt_dang17_p3_b4_c8_hh6(self):
    # Real-world 2: Dai ruy-bang cat phan that no roi gap doi 2 lan
    q = random.choice([25, 30, 35, 40, 45])
    rem = 4 * q
    knot = random.choice([12, 16, 20, 24])
    L = rem + knot
    half_rem = 2 * q
    kq_str = str(q)
    noidungcauhoi = ('Một dải ruy-băng thẳng dài $%d\\text{ cm}$. Bạn Hà cắt bỏ một đoạn dài $%d\\text{ cm}$ ở một đầu để thắt nơ. Phần ruy-băng còn lại, bạn Hà gập đôi để hai đầu trùng nhau và đánh dấu điểm $M$ là chỗ bị gập, sau đó tiếp tục gập đôi nửa dải ruy-băng tính từ $M$ đến một đầu của phần dây còn lại để đánh dấu điểm $N$. Khoảng cách từ điểm $M$ đến điểm $N$ bằng bao nhiêu xăng-ti-mét?' % (L, knot))
    loigiai = ('Phần dải ruy-băng còn lại sau khi cắt bỏ đoạn thắt nơ dài: $%d - %d = %d\\text{ (cm)}$.\\\nKhi gập đôi phần ruy-băng còn lại, $M$ là trung điểm nên mỗi nửa dài: $\\dfrac{%d}{2} = %d\\text{ (cm)}$.\\\nTiếp tục gập đôi nửa dải ruy-băng đó tại $N$ thì $N$ là trung điểm của đoạn từ $M$ đến đầu dây.\\\nVậy khoảng cách $MN$ là: $\\dfrac{%d}{2} = %d\\text{ (cm)}$.' % (L, knot, rem, rem, half_rem, half_rem, q))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
