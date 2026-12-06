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

def bt_dang16_p3_b3_c3_hh7(self):
    # Dạng 16: Ứng dụng trong thiết kế cầu thang / lan can
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        g_nghieng = random.randint(26, 42)
        kq = 180 - g_nghieng
        kq_str = str(kq)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (S1) at (0,0);\n'
            '\\coordinate (S2) at (6.5,0);\n'
            '\\coordinate (B1) at (1.5,1.2);\n'
            '\\coordinate (B2) at (4.5,1.2);\n'
            '\\coordinate (T1) at (0.8,0);\n'
            '\\coordinate (T2) at (5.2,2.8);\n'
            '\\coordinate (A) at (intersection of S1--S2 and T1--T2);\n'
            '\\coordinate (B) at (intersection of B1--B2 and T1--T2);\n'
            '\\draw[line width=1pt] (S1)--(S2) (B1)--(B2) (T1)--(T2);\n'
            '\\fill (A) circle (1pt) node[below right] {$A$};\n'
            '\\fill (B) circle (1pt) node[above left] {$B$};\n'
            '\\node[below] at (5.8,0) {Mặt sàn};\n'
            '\\node[right] at (4.5,1.2) {Mặt bậc thang};\n'
            '\\node[above left] at (5.0,2.7) {Tay vịn};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Một cầu thang bộ có các mặt bậc thang nằm ngang song song với mặt sàn. '
            'Thanh tay vịn thẳng của cầu thang tạo với mặt sàn một góc nghiêng nhọn bằng $%s^\\circ$ (như hình vẽ). '
            'Hỏi tại vị trí tay vịn đi qua đường thẳng chứa mặt bậc thang ở điểm $B$, góc tù tạo bởi thanh tay vịn và mặt bậc thang đó bằng bao nhiêu độ?\\\\'
            '%s'
            % (g_nghieng, hinh_ve)
        )

        loigiai = (
            'Mô hình hóa mặt sàn và mặt bậc thang là hai đường thẳng song song, thanh tay vịn thẳng là đường thẳng cắt hai đường thẳng song song đó lần lượt tại $A$ và $B$.\\\\'
            'Vì mặt bậc thang song song với mặt sàn nên góc nhọn tạo bởi thanh tay vịn và mặt bậc thang tại $B$ bằng góc nghiêng nhọn tạo bởi tay vịn và mặt sàn tại $A$ (hai góc đồng vị) và bằng $%s^\\circ$.\\\\'
            'Tại điểm $B$, góc tù và góc nhọn tạo bởi thanh tay vịn và mặt bậc thang là hai góc kề bù nên số đo góc tù cần tìm là:\\\\'
            '$180^\\circ - %s^\\circ = %s^\\circ$.\\\\'
            'Vậy góc tù tạo bởi thanh tay vịn và mặt bậc thang bằng $%s^\\circ$.'
            % (g_nghieng, g_nghieng, kq_str, kq_str)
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
