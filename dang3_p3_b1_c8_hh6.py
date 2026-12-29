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

def bt_dang3_p3_b1_c8_hh6(self):
    n = random.choice([6, 7, 8, 9, 10, 11])
    k = random.choice([3, 4, 5])
    while k >= n:
        k = random.choice([3, 4])
    c_n = int(sp.binomial(n, 2))
    c_k = int(sp.binomial(k, 2))
    ans = c_n - c_k + 1
    kq_str = str(ans)
    noidungcauhoi = ('Cho $%d$ đường thẳng phân biệt đôi một cắt nhau, trong đó có đúng $%d$ đường thẳng cùng đi qua một điểm $O$, ngoài ra không có ba đường thẳng nào khác cùng đi qua một điểm. Hỏi $%d$ đường thẳng đó tạo thành tất cả bao nhiêu giao điểm?' % (n, k, n))
    loigiai = (
        'Nếu không có ba đường thẳng nào cùng đi qua một điểm thì $%d$ đường thẳng đôi một cắt nhau tạo ra: $\\dfrac{%d \\cdot %d}{2} = %d$ (giao điểm).\\\\\n'
        'Tuy nhiên, $%d$ đường thẳng cùng đi qua điểm $O$ chỉ tạo ra duy nhất $1$ giao điểm là $O$ thay vì $\\dfrac{%d \\cdot %d}{2} = %d$ giao điểm.\\\\\n'
        'Do đó số giao điểm bị giảm đi là: $%d - 1 = %d$ (giao điểm).\\\\\n'
        'Vậy tổng số giao điểm tạo thành là: $%d - %d = %d$ (giao điểm).'
    ) % (n, n, n - 1, c_n, k, k, k - 1, c_k, c_k, c_k - 1, c_n, c_k - 1, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
