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


def _p1_wrap(noidungcauhoi, da, ds, loigiai):
    seen = {da}
    unique_ds = []
    for d in ds:
        if d not in seen:
            seen.add(d)
            unique_ds.append(d)
    assert len(unique_ds) == 3, 'Expected 3 distinct distractors'
    list_1 = ['\\True ' + da] + unique_ds
    random.shuffle(list_1)
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\choice \n' +
            '{' + str(list_1[0]) + '}\n' +
            '{' + str(list_1[1]) + '}\n' +
            '{' + str(list_1[2]) + '}\n' +
            '{' + str(list_1[3]) + '}\n' +
            '\\loigiai{' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang8_p1_b5_c9_ds6(self):
    mode = random.choice(['certain', 'impossible'])
    if mode == 'certain':
        k = random.choice([4, 6, 8])
        noidungcauhoi = 'Gieo một con xúc xắc cân đối $6$ mặt. Sự kiện nào sau đây \\textbf{luôn chắc chắn xảy ra} ở mọi lần gieo?'
        da = 'Số chấm xuất hiện nhỏ hơn $7$'
        ds = [
            'Số chấm xuất hiện là số chẵn',
            'Số chấm xuất hiện lớn hơn $4$',
            'Số chấm xuất hiện là số nguyên tố',
        ]
        lg = 'Vì số chấm trên các mặt xúc xắc chỉ từ $1$ đến $6$ nên luôn nhỏ hơn $7$ ở mọi lần gieo.'
    else:
        evens = [2, 4, 6, 8, 10]
        s_txt = '; '.join(str(z) for z in evens)
        noidungcauhoi = 'Một hộp chứa $5$ tấm thẻ ghi các số $%s$. Rút ngẫu nhiên một tấm thẻ từ hộp. Sự kiện nào sau đây \\textbf{không thể xảy ra}?' % s_txt
        da = 'Số ghi trên thẻ rút được là số lẻ'
        ds = [
            'Số ghi trên thẻ rút được chia hết cho $2$',
            'Số ghi trên thẻ rút được lớn hơn $3$',
            'Số ghi trên thẻ rút được là số nguyên tố',
        ]
        lg = 'Tất cả các thẻ trong hộp đều ghi số chẵn nên không bao giờ rút được thẻ ghi số lẻ (còn $2$ là số nguyên tố nên vẫn rút được).'
    return _p1_wrap(noidungcauhoi, da, ds, lg)
