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

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

def bt_dang4_p3_b2_c5_hh6(self):
    # Dạng 4: Tính diện tích phần cần tô thêm hoặc hình hoàn chỉnh đối xứng tâm O trên lưới ô vuông (TikZ)
    # Luoi (-3,-3) den (3,3), tam O(0,0) la giao diem luoi.
    # Mau to co dinh: 2 o da doi xung la (-1,0)..(0,1) va (0,-1)..(1,0);
    # va 4 o chua co doi tac: (-2,1), (-2,2), (1,2), (2,1).
    # So o can to them it nhat = 4; tong so o cua hinh hoan chinh = 6 + 4 = 10.
    k = random.choice([1, 2, 3, 4, 5, 6, 7, 8, 9])
    ask_type = random.choice(['add_area', 'total_area'])
    if ask_type == 'add_area':
        area = 4 * k * k
    else:
        area = 10 * k * k
    kq_str = str(area)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.58, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\foreach \\x/\\y in {-1/0, 0/-1, -2/1, -2/2, 1/2, 2/1}{\n'
        '  \\fill[black!30] (\\x,\\y) rectangle (\\x+1,\\y+1);\n'
        '}\n'
        '\\draw[step=1cm, black!70, thin] (-3,-3) grid (3,3);\n'
        '\\fill (0,0) circle (2.2pt) node[below left] {$O$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    if ask_type == 'add_area':
        noidungcauhoi = (
            'Trên lưới ô vuông gồm các ô vuông nhỏ có cạnh bằng $%s\\text{ cm}$, phần hình tô xám gồm $6$ ô vuông nhỏ và điểm $O$ là một nút lưới (như hình vẽ). Cần tô thêm ít nhất bao nhiêu xăng-ti-mét vuông nữa để thu được một hình nhận $O$ làm tâm đối xứng?\n%s'
            % (k, tikz)
        )
        loigiai = (
            'Trong $6$ ô vuông tô xám ban đầu, hai ô sát điểm $O$ ở góc phần tư thứ II và thứ IV đã tự đối xứng nhau qua $O$.\\\\'
            'Còn $4$ ô còn lại (gồm $2$ ô ở góc phần tư thứ II và $2$ ô ở góc phần tư thứ I) chưa có ô đối xứng tương ứng qua $O$.\\\\'
            'Do đó cần tô thêm ít nhất $4$ ô vuông nhỏ nữa.\\\\'
            'Diện tích phần tô thêm là: $4 \\cdot %s^2 = %s\\text{ (cm}^2\\text{)}$.\\\\'
            'Vậy đáp án là $%s$.'
            % (k, kq_str, kq_str)
        )
    else:
        noidungcauhoi = (
            'Trên lưới ô vuông gồm các ô vuông nhỏ có cạnh bằng $%s\\text{ cm}$, phần hình tô xám gồm $6$ ô vuông nhỏ và điểm $O$ là một nút lưới (như hình vẽ). Nếu tô thêm ít nhất số ô vuông nhỏ để thu được hình nhận $O$ làm tâm đối xứng thì diện tích của hình hoàn chỉnh bằng bao nhiêu xăng-ti-mét vuông?\n%s'
            % (k, tikz)
        )
        loigiai = (
            'Trong $6$ ô vuông tô xám ban đầu, có $2$ ô sát $O$ đã đối xứng nhau qua $O$; $4$ ô còn lại chưa có ô đối xứng qua $O$, nên cần tô thêm ít nhất $4$ ô nữa.\\\\'
            'Tổng số ô vuông của hình hoàn chỉnh là: $6 + 4 = 10$ (ô).\\\\'
            'Diện tích hình hoàn chỉnh là: $10 \\cdot %s^2 = %s\\text{ (cm}^2\\text{)}$.\\\\'
            'Vậy đáp án là $%s$.'
            % (k, kq_str, kq_str)
        )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
