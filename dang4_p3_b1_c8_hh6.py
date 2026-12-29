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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang4_p3_b1_c8_hh6(self):
    n = random.choice([6, 7, 8, 9, 10, 11, 12])
    k = random.choice([3, 4, 5])
    c_k = int(sp.binomial(k, 2))
    loss = c_k - 1
    L = int(sp.binomial(n, 2) - loss)
    c_n = L + loss
    kq_str = str(n)
    noidungcauhoi = ('Cho $n$ điểm phân biệt ($n \\ge 6$), trong đó có đúng $%d$ điểm thẳng hàng, ngoài ra không có ba điểm nào khác thẳng hàng. Biết rằng vẽ được tất cả $%d$ đường thẳng phân biệt đi qua ít nhất hai trong $n$ điểm đã cho. Tìm $n$.' % (k, L))
    loigiai = (
        'Vì $%d$ điểm thẳng hàng chỉ tạo ra $1$ đường thẳng thay vì $\\dfrac{%d \\cdot %d}{2} = %d$ đường thẳng, nên số đường thẳng bị giảm đi so với trường hợp không có ba điểm nào thẳng hàng là $%d - 1 = %d$ (đường thẳng).\\\\\n'
        'Do đó, nếu không có ba điểm nào thẳng hàng thì qua $n$ điểm vẽ được: $%d + %d = %d$ (đường thẳng).\\\\\n'
        'Ta có $\\dfrac{n(n - 1)}{2} = %d \\Rightarrow n(n - 1) = %d = %d \\cdot %d$.\\\\\n'
        'Vì $n$ là số tự nhiên ($n \\ge 6$) nên $n = %d$.'
    ) % (k, k, k - 1, c_k, c_k, loss, L, loss, c_n, c_n, 2 * c_n, n, n - 1, n)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
