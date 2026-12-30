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


def bt_dang9_p3_b5_c8_hh6(self):
    v = random.choice(['O', 'M', 'I'])
    m = random.choice([2, 3, 4])
    k = random.choice([2, 3, 4])
    edge_pts = random.choice([2, 3])
    ans = m * k
    kq_str = str(ans)
    noidungcauhoi = ('Cho góc $\\widehat{x%sy}$ không phải góc bẹt. Vẽ $%d$ tia phân biệt chung gốc $%s$ nằm hoàn toàn bên trong góc $\\widehat{x%sy}$. Trên mỗi cạnh $%sx, %sy$ lấy $%d$ điểm khác $%s$, và trên mỗi tia trong $%d$ tia bên trong lấy $%d$ điểm khác $%s$. Hỏi trong tất cả các điểm đã lấy (kể cả đỉnh $%s$), có tất cả bao nhiêu điểm là điểm trong của góc $\\widehat{x%sy}$?' % (v, m, v, v, v, v, edge_pts, v, m, k, v, v, v))
    loigiai = ('Đỉnh $%s$ và $2 \\cdot %d = %d$ điểm nằm trên hai cạnh $%sx, %sy$ không phải là điểm trong của góc $\\widehat{x%sy}$.\\\\\nVì cả $%d$ tia vẽ thêm đều nằm trong góc $\\widehat{x%sy}$ nên mọi điểm khác $%s$ nằm trên mỗi tia đó đều là điểm trong của góc $\\widehat{x%sy}$.\\\\\nVậy số điểm trong của góc $\\widehat{x%sy}$ là: $%d \\cdot %d = %d$ (điểm).' % (v, edge_pts, 2 * edge_pts, v, v, v, m, v, v, v, v, m, k, ans))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
