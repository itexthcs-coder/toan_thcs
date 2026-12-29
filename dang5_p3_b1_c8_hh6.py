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

def bt_dang5_p3_b1_c8_hh6(self):
    p = random.choice([3, 4, 5, 6, 7])
    q = random.choice([3, 4, 5, 6, 7])
    l1, l2 = random.sample(['a', 'b', 'd', 'm', 'n'], 2)
    ans = 2 + p * q
    kq_str = str(ans)
    noidungcauhoi = ('Cho hai đường thẳng phân biệt $%s$ và $%s$ cắt nhau tại điểm $O$. Trên đường thẳng $%s$ lấy thêm $%d$ điểm phân biệt khác $O$, trên đường thẳng $%s$ lấy thêm $%d$ điểm phân biệt khác $O$. Hỏi qua tất cả $%d$ điểm đã cho (gồm điểm $O$ và $%d$ điểm vừa lấy) vẽ được tất cả bao nhiêu đường thẳng phân biệt đi qua ít nhất hai điểm?' % (l1, l2, l1, p, l2, q, 1 + p + q, p + q))
    loigiai = (
        'Các đường thẳng phân biệt vẽ được gồm:\\\\\n'
        '- Đường thẳng $%s$ (đi qua $O$ và $%d$ điểm trên $%s$): $1$ đường thẳng.\\\\\n'
        '- Đường thẳng $%s$ (đi qua $O$ và $%d$ điểm trên $%s$): $1$ đường thẳng.\\\\\n'
        '- Các đường thẳng đi qua $1$ điểm khác $O$ trên $%s$ và $1$ điểm khác $O$ trên $%s$: có $%d \\cdot %d = %d$ đường thẳng đôi một phân biệt.\\\\\n'
        'Vậy tổng cộng vẽ được $1 + 1 + %d = %d$ (đường thẳng).'
    ) % (l1, p, l1, l2, q, l2, l1, l2, p, q, p * q, p * q, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
