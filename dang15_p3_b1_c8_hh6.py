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

def bt_dang15_p3_b1_c8_hh6(self):
    k = random.choice([2, 3, 4, 5, 6, 7])
    ans = 3 + 3 * k * k
    kq_str = str(ans)
    lines = random.sample(['a', 'b', 'c', 'd', 'm', 'n'], 3)
    l1, l2, l3 = lines[0], lines[1], lines[2]
    noidungcauhoi = ('Cho ba đường thẳng phân biệt $%s, %s, %s$ cùng đi qua một điểm $O$. Trên mỗi đường thẳng đó lấy thêm $%d$ điểm phân biệt khác $O$ (biết không có ba điểm nào nằm trên ba đường thẳng khác nhau thẳng hàng). Hỏi từ tất cả $%d$ điểm đã cho (gồm điểm $O$ và $%d$ điểm vừa lấy) vẽ được tất cả bao nhiêu đường thẳng phân biệt?' % (l1, l2, l3, k, 1 + 3 * k, 3 * k))
    loigiai = (
        'Số đường thẳng phân biệt vẽ được gồm:\\\\\n'
        '- Ba đường thẳng ban đầu $%s, %s, %s$ cùng đi qua $O$: $3$ đường thẳng.\\\\\n'
        '- Nối từng cặp điểm khác $O$ nằm trên hai đường thẳng khác nhau:\\\\\n'
        '+ Giữa $%s$ và $%s$ có $%d \\cdot %d = %d$ đường thẳng.\\\\\n'
        '+ Giữa $%s$ và $%s$ có $%d \\cdot %d = %d$ đường thẳng.\\\\\n'
        '+ Giữa $%s$ và $%s$ có $%d \\cdot %d = %d$ đường thẳng.\\\\\n'
        'Vì không có ba điểm nào trên ba đường thẳng đó thẳng hàng nên tất cả các đường thẳng vừa đếm đều phân biệt.\\\\\n'
        'Vậy tổng số đường thẳng vẽ được là: $3 + 3 \\cdot %d = %d$ (đường thẳng).'
    ) % (l1, l2, l3, l1, l2, k, k, k * k, l2, l3, k, k, k * k, l3, l1, k, k, k * k, k * k, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
