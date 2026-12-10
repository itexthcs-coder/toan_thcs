# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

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
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)
from sympy.abc import x, y, z, t
from math import degrees
from sympy import simplify, collect
from itertools import combinations
import itertools
from functools import wraps

def bt_dang3_p4_b2_c7_ds7(self):
    # Dạng 3: Thu gọn, sắp xếp và xác định bậc của đa thức chứa lũy thừa tổng quát n
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a1 = random.choice([2, 3, 4, 5])
        a2 = random.choice([2, 3, 4, 5])
        b1 = random.choice([2, 3, 4, 6, 7])
        c1 = random.choice([2, 3, 4, 5])
        d0 = random.choice([3, 5, 7, 8, 9])
        tong_a = a1 + a2

        noidungcauhoi = ('''Cho biểu thức $A(x) = %sx^{n+2} - %sx^n + %sx^{n+2} - %sx^{n+1} + %s$ với $n$ là số tự nhiên lớn hơn $1$.\\*
Hãy thu gọn, sắp xếp đa thức $A(x)$ theo lũy thừa giảm dần của biến và chỉ rõ bậc, hệ số cao nhất, hệ số tự do của $A(x)$.'''
                         % (a1, b1, a2, c1, d0))

        loigiai = ('''Vì $n$ là số tự nhiên lớn hơn $1$ nên $n + 2 > n + 1 > n > 0$.\\*
Ta thu gọn và sắp xếp đa thức $A(x)$ theo lũy thừa giảm dần của biến:\\*
$A(x) = (%sx^{n+2} + %sx^{n+2}) - %sx^{n+1} - %sx^n + %s$\\*
$A(x) = %sx^{n+2} - %sx^{n+1} - %sx^n + %s$.\\*
Trong dạng thu gọn của $A(x)$:\\*
- Hạng tử có bậc cao nhất là $%sx^{n+2}$ nên bậc của đa thức $A(x)$ là $n + 2$ và hệ số cao nhất là $%s$.\\*
- Hạng tử bậc $0$ là $%s$ nên hệ số tự do của $A(x)$ là $%s$.'''
                   % (a1, a2, c1, b1, d0,
                      tong_a, c1, b1, d0,
                      tong_a, tong_a,
                      d0, d0))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
