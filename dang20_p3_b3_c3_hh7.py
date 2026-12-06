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
### CÔNG CỤ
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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang20_p3_b3_c3_hh7(self):
    # Dạng 20: Ứng dụng trong thiết kế nội thất / đồ gỗ
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        g_nhon = random.randint(52, 74)
        kq = 180 - g_nhon
        kq_str = str(kq)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (D1) at (1.2,0.5);\n'
            '\\coordinate (D2) at (4.8,0.5);\n'
            '\\coordinate (H1) at (1.2,3.4);\n'
            '\\coordinate (H2) at (4.8,3.4);\n'
            '\\coordinate (M) at (1.2,1.3);\n'
            '\\coordinate (N) at (4.8,2.6);\n'
            '\\draw[line width=1pt] (H1)--(D1)--(D2)--(H2) (M)--(N);\n'
            '\\draw[line width=1pt] (1.2,0.7) -- (1.4,0.7) -- (1.4,0.5);\n'
            '\\draw[line width=1pt] (4.8,0.7) -- (4.6,0.7) -- (4.6,0.5);\n'
            '\\fill (M) circle (1pt) node[left] {$M$};\n'
            '\\fill (N) circle (1pt) node[right] {$N$};\n'
            '\\node[below] at (3.0,0.5) {Ván đáy};\n'
            '\\node[above] at (1.2,3.4) {Ván hông 1};\n'
            '\\node[above] at (4.8,3.4) {Ván hông 2};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Khi đóng một chiếc kệ sách gỗ, người thợ mộc kiểm tra thấy hai tấm ván hông đứng thẳng và cùng vuông góc với tấm ván đáy nằm ngang (như hình vẽ). '
            'Từ điểm $M$ trên tấm ván hông thứ nhất, người thợ lắp một thanh đỡ chéo $MN$ hướng lên trên tạo với tấm ván hông thứ nhất một góc nhọn bằng $%s^\\circ$, '
            'đầu $N$ chạm tới tấm ván hông thứ hai. Tính số đo góc tù tạo bởi thanh đỡ chéo $MN$ và phần phía trên của tấm ván hông thứ hai (đơn vị: độ).\\\\'
            '%s'
            % (g_nhon, hinh_ve)
        )

        loigiai = (
            'Vì hai tấm ván hông phân biệt cùng vuông góc với tấm ván đáy nằm ngang nên hai tấm ván hông song song với nhau.\\\\'
            'Thanh đỡ chéo $MN$ cắt hai tấm ván hông song song đó lần lượt tại $M$ và $N$.\\\\'
            'Góc nhọn tạo bởi thanh đỡ $MN$ và phần phía dưới của tấm ván hông thứ hai bằng góc nhọn tạo bởi $MN$ và phần phía trên của tấm ván hông thứ nhất (hai góc so le trong) và bằng $%s^\\circ$.\\\\'
            'Vì góc tù cần tìm kề bù với góc nhọn $%s^\\circ$ này tại điểm $N$ nên số đo góc tù bằng:\\\\'
            '$180^\\circ - %s^\\circ = %s^\\circ$.\\\\'
            'Vậy góc tù tạo bởi thanh đỡ chéo và tấm ván hông thứ hai bằng $%s^\\circ$.'
            % (g_nhon, g_nhon, g_nhon, kq_str, kq_str)
        )

        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{\n' + str(loigiai) + '}\n'
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
