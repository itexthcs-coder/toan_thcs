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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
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
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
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
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D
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

def bt_dang7_p2_b3_c5_ds7(self):
    # Dạng 7: Phân tích quy tắc chuẩn và lỗi sai kĩ thuật khi dựng biểu đồ đoạn thẳng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        buoc_nhay = random.choice([10, 20, 50])
        kc1 = random.choice([1, 2])
        kc2 = kc1 + 1
        ky_hieu = random.choice(['dấu sao ($*$)', 'dấu nhân ($\\times$)', 'hình thoi ($\\diamond$)'])

        noidungcauhoi = (
            'Khi lập biểu đồ đoạn thẳng từ một bảng thống kê gồm các mốc thời gian (tháng $1$, tháng $2$, tháng $4$, tháng $6$), một học sinh thực hiện các thao tác kĩ thuật sau:\\* '
            '(I) Đặt các mốc tháng $1$, tháng $2$, tháng $4$, tháng $6$ cách đều nhau trên trục ngang.\\* '
            '(II) Trên trục đứng, khoảng cách từ $0$ đến $%s$ dài $%s\\text{ cm}$, nhưng khoảng cách từ $%s$ đến $%s$ lại dài $%s\\text{ cm}$.\\* '
            '(III) Dùng %s để đánh dấu các điểm dữ liệu thay vì dấu chấm tròn.\\* '
            '(IV) Nối các điểm liên tiếp bằng những đường cong trơn tru thay vì đoạn thẳng.'
            % (buoc_nhay, kc1, buoc_nhay, 2 * buoc_nhay, kc2, ky_hieu)
        )

        da1_d = '\\True Thao tác (I) làm sai lệch trực quan về tốc độ biến thiên của đại lượng theo thời gian'
        da1_s = 'Thao tác (I) là hoàn toàn chính xác vì chỉ cần liệt kê đủ các mốc thời gian có trong bảng'
        lg1 = 'Khoảng cách từ tháng $1$ đến tháng $2$ là $1$ tháng, còn từ tháng $2$ đến tháng $4$ là $2$ tháng. Đặt các mốc này cách đều nhau trên trục ngang sẽ làm sai lệch độ dốc và tốc độ biến thiên theo thời gian.'

        da2_d = '\\True Thao tác (II) là sai quy tắc vì các khoảng chia đơn vị trên trục đứng phải bằng nhau'
        da2_s = 'Thao tác (II) là hợp lệ nếu số liệu tập trung nhiều ở khoảng từ $%s$ đến $%s$' % (buoc_nhay, 2 * buoc_nhay)
        lg2 = 'Trên cùng một trục tọa độ, mỗi đơn vị độ dài phải ứng với một giá trị không đổi. Không được tự ý co giãn khoảng cách giữa các vạch chia.'

        da3_d = '\\True Thao tác (III) được phép sử dụng trong biểu đồ đoạn thẳng'
        da3_s = 'Thao tác (III) là sai vì biểu đồ đoạn thẳng bắt buộc chỉ dùng dấu chấm tròn'
        lg3 = 'Theo quy ước biểu đồ đoạn thẳng, có thể dùng các biểu tượng khác nhau như dấu chấm tròn, dấu nhân, dấu sao,... để biểu diễn các điểm dữ liệu.'

        da4_d = '\\True Thao tác (IV) không đúng chuẩn quy trình vẽ biểu đồ đoạn thẳng'
        da4_s = 'Thao tác (IV) giúp biểu đồ đoạn thẳng đẹp và chính xác hơn'
        lg4 = 'Trong biểu đồ đoạn thẳng, hai điểm dữ liệu liên tiếp bắt buộc phải được nối với nhau bằng một đoạn thẳng.'

        def count_true(ans):
            return sum('\\True' in x for x in ans)

        while True:
            c1 = random.choice([da1_d, da1_s])
            c2 = random.choice([da2_d, da2_s])
            c3 = random.choice([da3_d, da3_s])
            c4 = random.choice([da4_d, da4_s])
            if 1 <= count_true([c1, c2, c3, c4]) <= 3:
                break

        comb = list(zip([c1, c2, c3, c4], [lg1, lg2, lg3, lg4]))
        random.shuffle(comb)
        ans_s, sol_s = zip(*comb)

        content = (
            '\\begin{minipage}{\\textwidth}\n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
            '\\choiceTFn\n'
            '{' + str(ans_s[0]) + '}\n'
            '{' + str(ans_s[1]) + '}\n'
            '{' + str(ans_s[2]) + '}\n'
            '{' + str(ans_s[3]) + '}\n'
            '\\loigiai{\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item ' + str(sol_s[0]) + '\n'
            '\\item ' + str(sol_s[1]) + '\n'
            '\\item ' + str(sol_s[2]) + '\n'
            '\\item ' + str(sol_s[3]) + '\n'
            '\\end{enumEX}}\n'
            '\\end{ex}\n\\end{minipage}\n\n'
        )
        return content
