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
def bt_dang8_p3_b2_c8_hh6(self):
    k = random.choice([2, 3, 4, 5, 6, 7, 8])
    m = random.choice([3, 4, 5, 6, 7, 8, 9])
    ox_pts = 1 + k
    total_pts = 1 + ox_pts + m
    ans = 2 * total_pts
    kq_str = str(ans)
    noidungcauhoi = (
        'Trên đường thẳng $xy$ lấy điểm $O$. Trên tia $Ox$ lấy một số điểm phân biệt khác $O$, trên tia $Oy$ lấy một số điểm phân biệt khác $O$. '
        'Gọi $A$ là điểm thuộc tia $Ox$ sao cho giữa $O$ và $A$ không có điểm nào trong các điểm đã lấy, nhưng $A$ lại nằm giữa $O$ và đúng $%d$ điểm khác. '
        'Biết rằng điểm $O$ nằm giữa $A$ và đúng $%d$ điểm đã lấy trên tia $Oy$. '
        'Hỏi trên đường thẳng $xy$ có tất cả bao nhiêu tia phân biệt có gốc tại một trong các điểm đã đánh dấu (kể cả điểm $O$)?'
    ) % (k, m)
    loigiai = (
        'Vì $A$ thuộc tia $Ox$ ($A \\ne O$) và giữa $O$ và $A$ không có điểm nào trong các điểm đã lấy, nên mọi điểm khác $O$ và $A$ trên tia $Ox$ đều nằm xa $O$ hơn $A$ (tức là $A$ nằm giữa $O$ và các điểm đó).\\\\\n'
        'Vì $A$ nằm giữa $O$ và đúng $%d$ điểm khác nên trên tia $Ox$ (khác $O$) có đúng $1 + %d = %d$ điểm (gồm $A$ và $%d$ điểm kia).\\\\\n'
        'Điểm $O$ nằm giữa $A$ và tất cả các điểm thuộc tia $Oy$ (khác $O$), do đó trên tia $Oy$ (khác $O$) có đúng $%d$ điểm.\\\\\n'
        'Tổng số điểm đã đánh dấu trên đường thẳng $xy$ (kể cả $O$) là: $1 + %d + %d = %d$ (điểm).\\\\\n'
        'Mỗi điểm là gốc của hai tia đối nhau trên $xy$, nên số tia phân biệt thu được là: $2 \\cdot %d = %d$ (tia).'
    ) % (k, k, ox_pts, k, m, ox_pts, m, total_pts, total_pts, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
