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

def bt_dang19_p3_b1_c8_hh6(self):
    p = random.choice([3, 4, 5, 6])
    q = random.choice([3, 4, 5, 6])
    r = random.choice([1, 2])
    total_pts = 1 + p + q + r
    ans = 2 + p * q + r * (1 + p + q) + int(sp.binomial(r, 2))
    kq_str = str(ans)
    noidungcauhoi = ('Một hệ thống đường sắt gồm hai tuyến đường thẳng cắt nhau tại ga trung tâm $O$. Trên tuyến thứ nhất (không kể ga $O$) có $%d$ nhà ga; trên tuyến thứ hai (không kể ga $O$) có $%d$ nhà ga. Ngoài ra còn có $%d$ nhà ga ngoại ô nằm ngoài hai tuyến trên sao cho không có ba nhà ga nào thẳng hàng (ngoài các nhà ga nằm trên hai tuyến ban đầu). Người ta vẽ các đường bay thẳng nối từng cặp hai nhà ga bất kì trong $%d$ nhà ga đó. Hỏi vẽ được tất cả bao nhiêu đường thẳng phân biệt?' % (p, q, r, total_pts))
    c_r = int(sp.binomial(r, 2))
    ext_conn = r * (1 + p + q)
    loigiai = (
        'Số đường thẳng phân biệt vẽ được gồm:\\\\\n'
        '- Hai tuyến đường thẳng ban đầu: $2$ đường thẳng.\\\\\n'
        '- Các đường thẳng nối $1$ ga khác $O$ trên tuyến thứ nhất với $1$ ga khác $O$ trên tuyến thứ hai: $%d \\cdot %d = %d$ (đường thẳng).\\\\\n'
        '- Các đường thẳng nối $%d$ ga ngoại ô với $1 + %d + %d = %d$ ga trên hai tuyến ban đầu: $%d \\cdot %d = %d$ (đường thẳng).\\\\\n'
        '- Số đường thẳng nối giữa các ga ngoại ô với nhau: $%d$ đường thẳng.\\\\\n'
        'Vậy tổng số đường thẳng phân biệt là: $2 + %d + %d + %d = %d$ (đường thẳng).'
    ) % (p, q, p * q, r, p, q, 1 + p + q, r, 1 + p + q, ext_conn, c_r, p * q, ext_conn, c_r, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
