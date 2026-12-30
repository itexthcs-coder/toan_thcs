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


def bt_dang2_p4_b1_c9_ds6(self):
    ang_bad = random.choice([190, 205, 225])
    neg_bad = random.choice([-3, -6, -8])
    dec_bad = _fmt_dec(Decimal(str(random.choice(['2.5', '4.5', '7.5']))))
    comp_bad = random.choice([9, 15, 21])
    noidungcauhoi = (
        'Hãy chỉ ra và giải thích rõ vì sao có dữ liệu \\textbf{không hợp lí} trong từng dãy dữ liệu sau đây:\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Dãy số lượng đỉnh của các đa giác: $3; 4; %s; 5; %d; 6$.\n'
        '\\item Dãy số đo các góc trong tam giác và hình học phẳng: $35^\\circ; 90^\\circ; 145^\\circ; %d^\\circ; 180^\\circ$.\n'
        '\\item Dãy các số nguyên tố nhỏ hơn $25$: $2; 3; 5; 7; %d; 13; 19$.\n'
        '\\end{enumEX}'
    ) % (dec_bad, neg_bad, ang_bad, comp_bad)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Số lượng đỉnh của một đa giác phải là số tự nhiên từ $3$ trở lên, nên hai số liệu không hợp lí là $%s$ (số thập phân) và $%d$ (số âm).\n'
        '\\item Theo kiến thức về số đo góc, số đo của một góc không vượt quá $180^\\circ$, nên số liệu không hợp lí là $%d^\\circ$ (vì $%d^\\circ > 180^\\circ$).\n'
        '\\item Số nguyên tố là số tự nhiên lớn hơn $1$ chỉ có hai ước là $1$ và chính nó. Trong dãy trên, số $%d$ là hợp số nên là dữ liệu không hợp lí.\n'
        '\\end{enumEX}'
    ) % (dec_bad, neg_bad, ang_bad, ang_bad, comp_bad)
    return _p4_wrap(noidungcauhoi, loigiai)
