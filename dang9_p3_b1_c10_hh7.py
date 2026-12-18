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



def fmt_num(val):
    if isinstance(val, Decimal):
        val = float(val)
    if abs(val - round(val)) < 1e-9:
        return str(int(round(val)))
    s = ("%.2f" % val).rstrip('0').rstrip('.')
    return s.replace('.', ',')

def bt_dang9_p3_b1_c10_hh7(self):
    n = random.randint(3, 6)
    so_mat = random.choice([0, 1, 2])
    if so_mat == 2:
        ans = 12 * (n - 2)
        ask = 'được sơn đúng $2$ mặt'
        lg = (
            '''Các khối lập phương nhỏ được sơn đúng $2$ mặt là các khối nằm trên các cạnh của khối lập phương lớn nhưng không ở các đỉnh.\\\\
Mỗi cạnh dài $%s\\text{ cm}$ có $%s - 2 = %s$ khối như vậy.\\\\
Hình lập phương có $12$ cạnh nên số khối được sơn đúng $2$ mặt là $12 \\cdot %s = %s$ (khối).'''
            % (str(n), str(n), str(n - 2), str(n - 2), str(ans))
        )
    elif so_mat == 1:
        ans = 6 * ((n - 2) ** 2)
        ask = 'được sơn đúng $1$ mặt'
        lg = (
            '''Các khối lập phương nhỏ được sơn đúng $1$ mặt nằm ở phần giữa mỗi mặt của khối lớn (bỏ đi phần viền $1$ lớp ở mỗi cạnh).\\\\
Mỗi mặt có $(%s - 2)^2 = %s$ khối như vậy.\\\\
Hình lập phương có $6$ mặt nên số khối được sơn đúng $1$ mặt là $6 \\cdot %s = %s$ (khối).'''
            % (str(n), str((n - 2) ** 2), str((n - 2) ** 2), str(ans))
        )
    else:
        ans = (n - 2) ** 3
        ask = 'không được sơn mặt nào'
        lg = (
            '''Các khối lập phương nhỏ không được sơn mặt nào nằm hoàn toàn bên trong lõi (sau khi bỏ lớp ngoài ở cả $6$ mặt), tạo thành một khối lập phương cạnh $%s - 2 = %s\\text{ cm}$.\\\\
Số khối không được sơn mặt nào là $%s^3 = %s$ (khối).'''
            % (str(n), str(n - 2), str(n - 2), str(ans))
        )

    noidungcauhoi = (
        '''Người ta sơn toàn bộ $6$ mặt ngoài của một khối gỗ hình lập phương cạnh $%s\\text{ cm}$, sau đó cắt khối gỗ thành $%s$ khối lập phương nhỏ cạnh $1\\text{ cm}$. Hỏi có tất cả bao nhiêu khối lập phương nhỏ %s?'''
        % (str(n), str(n ** 3), ask)
    )
    dapan = '\\shortans[0]{$%s$}\n' % str(ans)
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(lg) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
