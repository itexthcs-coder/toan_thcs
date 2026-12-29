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


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang10_p4_b1_c8_hh6(self):
    n = random.choice([5, 6, 7])
    c_n = int(sp.binomial(n, 2))
    L_bad = c_n - 1
    noidungcauhoi = (
        'Cho $%d$ điểm phân biệt trong mặt phẳng. Vẽ tất cả các đường thẳng đi qua từng cặp điểm trong $%d$ điểm đó.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số đường thẳng phân biệt nhiều nhất và ít nhất có thể vẽ được; chỉ rõ khi nào đạt được mỗi trường hợp đó.\n'
        '\\item Hỏi có tồn tại cách bố trí $%d$ điểm phân biệt sao cho vẽ được đúng $%d$ đường thẳng phân biệt hay không? Vì sao?\n'
        '\\end{enumEX}'
    ) % (n, n, n, L_bad)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Số đường thẳng phân biệt vẽ được đạt giá trị:\\\\\n'
        '- Nhiều nhất là $\\dfrac{%d \\cdot %d}{2} = %d$ (đường thẳng), đạt được khi trong $%d$ điểm không có ba điểm nào thẳng hàng.\\\\\n'
        '- Ít nhất là $1$ đường thẳng, đạt được khi cả $%d$ điểm cùng nằm trên một đường thẳng.\n'
        '\\item Không thể bố trí $%d$ điểm để vẽ được đúng $%d$ đường thẳng. Thật vậy:\\\\\n'
        '- Nếu không có ba điểm nào thẳng hàng thì vẽ được $%d$ đường thẳng.\\\\\n'
        '- Nếu có ít nhất ba điểm thẳng hàng thì chỉ riêng ba điểm thẳng hàng đó đã làm giảm đi ít nhất $\\dfrac{3 \\cdot 2}{2} - 1 = 2$ đường thẳng, tức là tổng số đường thẳng vẽ được nhiều nhất chỉ có thể bằng $%d - 2 = %d$.\\\\\n'
        'Do đó không bao giờ có thể vẽ được đúng $%d = %d - 1$ đường thẳng.\n'
        '\\end{enumEX}'
    ) % (n, n - 1, c_n, n, n, n, L_bad, c_n, c_n, c_n - 2, L_bad, c_n)
    return _p4_wrap(noidungcauhoi, loigiai)
